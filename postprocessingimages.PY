import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY


def generate_image_from_text(prompt):
    API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs":prompt}
    response=requests.post(API_URL,headers=headers,json=payload)
    if response.status_code==200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"request failed {response.status_code}")
def post_process_image(image):
    enhancer = ImageEnhance.Brightness(image)
    bright_image = enhancer.enhance(1.2)
    enhancer = ImageEnhance.Contrast(bright_image)
    contrast_image = enhancer.enhance(1.3)
    soft_focus_image = contrast_image.filter(ImageFilter.GaussianBlur(Radius=2))
    return soft_focus_image
def main():
    print("welcome to post processing magic workshop \n this program generates an image from text and applies post processing edits.")
    print("Type exit if you want to quit.")
    while True:
        user_input = input("Enter a description for the image.")
        if user_input.lower()=="exit":
            print("bye")
            break
        try:
            print("generating image")
            image = generate_image_from_text(user_input)
            print("applying post processing effects")
            processed_image = post_process_image(image)
            processed_image.show()

            save_option = input("Would you like to save the image (yes/no)")
            if save_option.lower() == "yes":
                file_name=input("Enter a name for the file without extensions.")
                processed_image.save(f"{file_name}.png")
                print("image saved.")
            print("*"*80)
        except Exception as e:
            print("an error had occurred :", e)
if __name__ == "__main__":
    main()

