"""Validates worksheet headers against a SheetContract, header-level only.

No data rows are read and no MRP calculation is performed here.
"""

from dataclasses import dataclass
from typing import Optional, Sequence, Tuple

from openpyxl.worksheet.worksheet import Worksheet

from som_mrp.contracts.sheet_contracts import SheetContract
from som_mrp.errors.schema_errors import DuplicateColumnError, MissingRequiredColumnError


@dataclass(frozen=True)
class SheetContractValidationResult:
    """Outcome of validating a sheet's headers against its contract."""

    sheet_name: str
    missing_required_columns: Tuple[str, ...]
    duplicate_columns: Tuple[str, ...]
    unexpected_columns: Tuple[str, ...]

    @property
    def is_valid(self) -> bool:
        return not self.missing_required_columns and not self.duplicate_columns


class SheetContractValidator:
    """Compares real worksheet headers against a SheetContract."""

    def __init__(self, contract: SheetContract):
        self._contract = contract

    def validate(
        self, headers: Sequence[Optional[str]]
    ) -> SheetContractValidationResult:
        """Validate a raw header row against the contract."""
        present = [h for h in headers if not self._is_blank(h)]
        present_set = set(present)

        missing = tuple(
            column
            for column in self._contract.required_columns
            if column not in present_set
        )

        seen = set()
        duplicates = []
        for header in present:
            if header in seen:
                duplicates.append(header)
            else:
                seen.add(header)

        known_columns = set(self._contract.required_columns) | set(
            self._contract.optional_columns
        )
        unexpected = tuple(header for header in present if header not in known_columns)

        return SheetContractValidationResult(
            sheet_name=self._contract.sheet_name,
            missing_required_columns=missing,
            duplicate_columns=tuple(duplicates),
            unexpected_columns=unexpected,
        )

    def validate_worksheet(self, worksheet: Worksheet) -> SheetContractValidationResult:
        """Validate a worksheet's header row (row 1 only) against the contract."""
        row_iter = worksheet.iter_rows(min_row=1, max_row=1)
        try:
            header_row = next(row_iter)
        except StopIteration:
            headers: Tuple[Optional[str], ...] = tuple()
        else:
            headers = tuple(cell.value for cell in header_row)
        return self.validate(headers)

    def validate_or_raise(
        self, headers: Sequence[Optional[str]]
    ) -> SheetContractValidationResult:
        """Validate headers, raising on missing or duplicate columns."""
        result = self.validate(headers)
        if result.missing_required_columns:
            raise MissingRequiredColumnError(
                result.sheet_name, result.missing_required_columns
            )
        if result.duplicate_columns:
            raise DuplicateColumnError(result.sheet_name, result.duplicate_columns)
        return result

    @staticmethod
    def _is_blank(value: Optional[str]) -> bool:
        return value is None or (isinstance(value, str) and value.strip() == "")
