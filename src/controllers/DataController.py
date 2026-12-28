from fastapi import UploadFile

from .BaseController import BaseController 
from models import responsesignal


class DataController(BaseController):

    def __init__(self):
        super().__init__()
        self.size_scale=1048576 

    def validate_upload_file(self,file:UploadFile):
        if file.content_type not in self.app_settings.File_Allowed_Types:
            return False,responsesignal.file_type_not_supported.value

        if file.size > self.app_settings.File_Max_Size*self.size_scale:
            return False,responsesignal.file_size_exceeded.value

        return True,responsesignal.file_validated_success.value
    