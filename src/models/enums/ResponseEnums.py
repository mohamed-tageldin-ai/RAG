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
    PROJECT_NOT_FOUND_ERROR = "project_not_found"
    INSERT_INTO_VECTORDB_ERROR = "insert_into_vectordb_error"
    INSERT_INTO_VECTORDB_SUCCESS = "insert_into_vectordb_seccess"
    VECTORDB_COLLECTION_RETRIEVED = "vectordb_collection_retrieved"
    VECTORDB_SEARCH_ERROR = "vectordb_search_error"
    VECTORDB_SEARCH_SUCCESS = "vectordb_search_success"
    RAG_ANSERW_ERROR = "rag_answer_error"
    RAG_ANSWER_SUCCESS = "rag_answer_success"
    GENERATION_MODEL_NOT_SUPPORTED = "generation_model_not_supported"