import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageDraw, ImageFont

# ========== CONFIGURATION ==========
FRONT_TEMPLATE = "be3dce93-0105-4581-8bde-b39af41ea7a0.png"
BACK_TEMPLATE = "ce4ae1cf-ac5e-4f7d-8317-be78ac72eddc.png"
FONT_PATH = "arial.ttf"  # Use any system font path if needed

# ========== FUNCTION TO GENERATE ID CARD ==========
def generate_id_card(data, photo_path):
    front = Image.open(FRONT_TEMPLATE).convert("RGBA")
    back = Image.open(BACK_TEMPLATE).convert("RGBA")

    # Add photo
    photo = Image.open(photo_path).resize((200, 240))
    front.paste(photo, (150, 230))

    # Draw text on front
    draw = ImageDraw.Draw(front)
    font_bold = ImageFont.truetype(FONT_PATH, 36)
    font_text = ImageFont.truetype(FONT_PATH, 28)

    draw.text((280, 490), data['name'], fill="navy", font=font_bold)
    draw.text((180, 550), f"Programme: {data['programme']}", fill="black", font=font_text)
    draw.text((180, 590), f"Register No: {data['register_no']}", fill="black", font=font_text)
    draw.text((180, 630), f"Valid From: {data['validity']}", fill="black", font=font_text)
    draw.text((180, 670), f"Address: {data['address']}", fill="black", font=font_text)

    # Draw text on back
    draw_back = ImageDraw.Draw(back)
    draw_back.text((180, 240), f"Blood Group: {data['blood_group']}", fill="black", font=font_text)
    draw_back.text((180, 280), f"Date of Birth: {data['dob']}", fill="black", font=font_text)
    draw_back.text((180, 320), f"Address: {data['address2']}", fill="black", font=font_text)
    draw_back.text((180, 400), f"Pin: {data['pin']}", fill="black", font=font_text)
    draw_back.text((180, 440), f"Perm. Cont. No: {data['perm_contact']}", fill="black", font=font_text)
    draw_back.text((180, 480), f"Emg. Cont. No: {data['emg_contact']}", fill="black", font=font_text)
    draw_back.text((180, 520), f"E-mail ID: {data['email']}", fill="black", font=font_text)

    # Combine both sides vertically
    total_height = front.height + back.height + 40
    final_img = Image.new("RGBA", (front.width, total_height), "white")
    final_img.paste(front, (0, 0))
    final_img.paste(back, (0, front.height + 40))

    final_img.save("generated_id_card.png")
    print("✅ ID card generated: generated_id_card.png")

# ========== GUI ==========
def open_gui():
    root = tk.Tk()
    root.title("ID Card Generator")

    entries = {}
    fields = ["name", "programme", "register_no", "validity", "address",
              "blood_group", "dob", "address2", "pin",
              "perm_contact", "emg_contact", "email"]

    for i, field in enumerate(fields):
        tk.Label(root, text=field.replace("_", " ").title() + ":").grid(row=i, column=0, sticky='w')
        e = tk.Entry(root, width=40)
        e.grid(row=i, column=1)
        entries[field] = e

    def upload_photo():
        photo_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png")])
        entries['photo_path'] = photo_path
        tk.Label(root, text="Photo selected").grid(row=len(fields)+1, column=1, sticky='w')

    def submit():
        data = {f: entries[f].get() for f in fields}
        photo = entries.get('photo_path', '')
        if not photo:
            print("❌ Please select a photo first.")
            return
        generate_id_card(data, photo)

    tk.Button(root, text="Upload Photo", command=upload_photo).grid(row=len(fields), column=0, pady=10)
    tk.Button(root, text="Generate ID Card", command=submit).grid(row=len(fields), column=1, pady=10)

    root.mainloop()

open_gui()
