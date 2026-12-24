from enum import Enum

class ResponseSignals(Enum):

    FILE_VALIDATED_SUCCESSFULLY = "file_validated_successfully"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_SIZE_TOO_BIG = "file_size_too_big"
    FILE_UPLOADED_SUCCESSFULLY = "file_uploaded"
    FILE_UPLOAD_FAILED = "file_upload_failed"
    PROCESS_SUCCESS = "Process_success"
    PROCESS_FAILED = "Process_failed"
    NO_FILES_ERROR = "not_files_found"
    FILE_ID_ERROR = "no_file_found_with_this_id"