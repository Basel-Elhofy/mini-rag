from enum import Enum

class responsesignal(Enum):
    
    file_type_not_supported="file_type_not_supported"
    file_size_exceeded="file_sized_exceeded"
    file_upload_success="success"
    file_upload_failed="failed"
    file_uploaded_success="success"
    file_validated_success="file_validate_sucessfully"
    PROCESSING_SUCCESS="processing_success"
    PROCESSING_FAILED="processing_failed"