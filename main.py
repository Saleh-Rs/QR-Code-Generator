from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
import qrcode
from PIL import Image, ImageTk

qr_image = None

# ---------- generate function ----------


def generate():
    global qr_image
    data = entry.get().strip()

    if data == '':
        messagebox.showwarning('!!!', 'لطفا متن یا لینک وارد کنید')
        return

    qr_image = qrcode.make(data)

    image = qr_image.resize((260, 260))

    photo = ImageTk.PhotoImage(image)
    qr_label.config(image=photo)
    qr_label.image = photo

# ---------- Clear function ----------


def clear():
    entry.delete(0, END)
    qr_label.config(image='')
    qr_label.image = None

# ---------- Save function ----------


def save():
    global qr_image
    if qr_image is None:
        messagebox.showwarning('!!!', 'بسازید QR Code ابتدا یک')
        return
    file_path = filedialog.asksaveasfilename(defaultextension='.png', filetypes=[
                                             ('PNG Files', '*.png')], title='Save QR Code')
    if file_path:
        qr_image.save(file_path)

# ---------- Exit function ----------


def exitt():
    answer = messagebox.askyesno('خروج', 'آیا میخواهید از برنامه خارج شوید؟')
    if answer == True:
        window.destroy()


# ---------- Window ----------

window = Tk()
window.title('Qr generator')
window.geometry('700x700+500+200')
window.resizable(False, False)
window.config(bg="#b4ede9")

# ---------- Title ----------
title = Label(window, text='کد QR سازنده', font=(
    '', 27, 'bold'), bg="#b4ede9", fg="#043236")
title.place(width=250, height=50, x=225, y=18)

# ---------- Lines ----------
line1 = Label(bg="#07474D").place(width=710, height=4, y=70)
line2 = Label(bg="#07474D").place(width=4, height=710, x=16)
line3 = Label(bg="#07474D").place(width=4, height=710, x=680)
line4 = Label(bg="#07474D").place(width=317, height=8, x=191, y=292)
line5 = Label(bg="#07474D").place(width=8, height=314, x=191, y=293)
line6 = Label(bg="#07474D").place(width=8, height=314, x=500, y=293)
line7 = Label(bg="#07474D").place(width=317, height=8, x=191, y=600)

# ---------- Label ----------
label = Label(window, text=' : لینک یا متن',
              font=('', 21, 'bold'), bg="#b4ede9", fg="#07474D")
label.place(width=155, height=36, x=517, y=85)

# ---------- Entry ----------
entry = Entry(window, font=('', 14))
entry.place(width=550, height=40, x=70, y=140)
entry.focus()

# ---------- Buttons ----------
generate_button = Button(window, text='QR code تولید', font=(
    '', 23, 'bold'), bg='#074247', fg='#b4ede9', bd=5, command=generate)
generate_button.place(width=210, height=50, x=240, y=210)

save_qr = Button(window, text='ذخیره تصویر', font=(
    '', 22, 'bold'), bg="#074247", fg='#b4ede9', bd=5, command=save)
save_qr.place(width=180, height=50, x=480, y=635)

clear_button = Button(window, text='پاک کردن', font=(
    '', 22, 'bold'), bg="#074247", fg='#b4ede9', bd=5, command=clear)
clear_button.place(width=110, height=50, x=295, y=635)

exit_button = Button(window, text='خروج از برنامه', font=(
    '', 21, 'bold'), bg="#b21313", fg='#b4ede9', bd=5, command=exitt)
exit_button.place(width=180, height=50, x=35, y=635)

main_exit_button = (window.protocol('WM_DELETE_WINDOW', exitt))

# ---------- QR Image ----------
qr_label = Label(window)
qr_label.place(width=300, height=300, x=200, y=300)

mainloop()
