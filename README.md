# 🧩 Image Steganography using Python (LSB Encoding)

## 🎯 Objective
To hide secret text inside an image using the Least Significant Bit (LSB) encoding method.

## 🧠 Concept
Each pixel in a digital image contains RGB values (0–255).  
By changing the least significant bit (last bit) of these values, we can embed secret binary data without visibly altering the image.  
This process allows us to hide text messages inside an image — invisible to the human eye.


## 🛠️ Technologies Used
- **Python**
- **Pillow (PIL)** for image processing


## ⚙️ How to Run

### 1️⃣ Install Required Library
```bash
pip install pillow