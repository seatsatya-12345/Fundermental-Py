import cloudinary
from cloudinary.uploader import upload
from fastapi import UploadFile
import os

def to_cloudinary (image: UploadFile)-> str: 
    cloudinary.config(
        cloud_name = os.getenv("Satya_Name"),
        api_key = os.getenv("Satya_API_KEY"),
        api_secret = os.getenv("Satya_API_SECRET")
    )
    result = upload(image.file , folder ="teachers")
    return result["secure_url"]