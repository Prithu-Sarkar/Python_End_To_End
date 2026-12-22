"""Custom exceptions for the converter."""


class ConverterError(Exception):
    """Base class for every error raised by this package."""


class InvalidRecordError(ConverterError):
    """One record failed validation."""

    def __init__(self, row_number, message):
        self.row_number = row_number
        self.message = message
        super().__init__(f"Row {row_number}: {message}")
