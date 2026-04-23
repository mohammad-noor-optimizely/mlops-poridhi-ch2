import sys
from src.logger import logging
class CustomException(Exception):
    """Custom exception class for the project."""

    def __init__(self, error_message: str, error_detail: sys):
        super().__init__(error_message)
        self.error_message = self._generate_detailed_error_message(error_message,error_detail)

    @staticmethod
    def _generate_detailed_error_message(error_message: str, error_detail: sys) -> str:
        """
        Generate a detailed error message including file name, line number, and error description. 
        
        Args:
            error_message (str): The error message.
            error_detail (sys): The system information.

        Returns:
            str: The detailed error message.
        """
        _,_,exc_tb = error_detail.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename

        detailed_message = (
           f"Error occurred in Python script:" 
           f"\n-> File: {file_name}"
           f"\n-> Line: {exc_tb.tb_lineno}"
           f"\n-> Error: {error_message}"
        )
        logging.error(detailed_message)
        return detailed_message
    
    def __str__(self):
        return self.error_message