#インポート
import tkinter as tk
from recipe_datas import recipes

#-----------------------------------------
#データ管理
ingredients = []

#-----------------------------------------
#画面切り替え
def back_to_menu():
    ingredient_frame.pack_forget()
    recipe_frame.pack_forget()
    menu_frame.pack()

def register_ingredients():
    """食材の登録に進む"""
    menu_frame.pack_forget()
    ingredient_frame.pack()

def choose_recipeis():
    """レシピの選定に進む"""
    menu_frame.pack_forget()
    recipe_frame.pack()

#食材管理関連
def add_ingredient():
    ingredient = entry1.get().strip()
    if ingredient:
        ingredients.append(ingredient)
        entry1.delete(0, tk.END)
        ingredient_listbox.insert(tk.END, ingredient)

def delete_ingredient():
    selected = ingredient_listbox.curselection()
    if selected:
        for index in reversed(selected):
            ingredient_listbox.delete(index)
            ingredients.pop(index)

#レシピ管理関連
def show_recipes():
    selected_category = category.get()
    recipe_listbox.delete(0, tk.END)
    for recipe in recipes:
        if selected_category == recipe["category"]:
            recipe_listbox.insert(tk.END, recipe["name"])


#-----------------------------------------
#ウィンドウ・画面作成
root = tk.Tk()
root.geometry("800x600")
root.resizable(False, False)

#-----------------------------------------
menu_frame = tk.Frame(root)

#-----------------------------------------
#食材登録関連
ingredient_frame = tk.Frame(root)
lbl3 = tk.Label(ingredient_frame, text="食材")
btn3 = tk.Button(ingredient_frame,
                 text="戻る",
                 command=back_to_menu)
btn5 = tk.Button(ingredient_frame,
                 text="食材を登録する",
                 command=add_ingredient)
entry1 = tk.Entry(ingredient_frame)
lbl5 = tk.Label(ingredient_frame, text="食材リスト")
ingredient_listbox = tk.Listbox(ingredient_frame,
                                selectmode=tk.EXTENDED)
btn6 = tk.Button(ingredient_frame,
                 text="選択した食材を削除",
                 command=delete_ingredient)


lbl3.pack()
entry1.pack()
btn5.pack()
lbl5.pack()
ingredient_listbox.pack()
btn6.pack()
btn3.pack()


#-----------------------------------------
#レシピ選定関連
recipe_frame = tk.Frame(root)
lbl4 = tk.Label(recipe_frame, text="レシピ選び")
btn4 = tk.Button(recipe_frame,
                 text="戻る",
                 command=back_to_menu)
category = tk.StringVar()
category.set("和食")
radio1 = tk.Radiobutton(recipe_frame,
                        text="和食",
                        variable=category,
                        value="和食")
radio2 = tk.Radiobutton(recipe_frame,
                        text="洋食",
                        variable=category,
                        value="洋食")
radio3 = tk.Radiobutton(recipe_frame,
                        text="中華",
                        variable=category,
                        value="中華")
btn7 = tk.Button(recipe_frame,
                 text="レシピを表示",
                 command=show_recipes)
recipe_listbox = tk.Listbox(recipe_frame)

lbl4.pack()
radio1.pack()
radio2.pack()
radio3.pack()
btn7.pack()
recipe_listbox.pack()
btn4.pack()

#-----------------------------------------
lbl1 = tk.Label(menu_frame, text="レシピ提案アプリ")
btn1 = tk.Button(menu_frame,
                 text="食材の登録に進む",
                 command=register_ingredients)
btn2 = tk.Button(menu_frame,
                 text="レシピの選定に進む", 
                 command=choose_recipeis)

#-----------------------------------------


#-----------------------------------------
lbl1.pack()
btn1.pack()
btn2.pack()

menu_frame.pack()

tk.mainloop()