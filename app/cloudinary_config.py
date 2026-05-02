import cloudinary
import cloudinary.uploader

cloudinary.config(
    cloud_name="YOUR_CLOUD_NAME",
    api_key="YOUR_API_KEY",
    api_secret="YOUR_API_SECRET"
)

def upload_image(file):
    result = cloudinary.uploader.upload(file)
    return result["secure_url"]