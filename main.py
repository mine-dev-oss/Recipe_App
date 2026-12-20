#インポート
import tkinter as tk
from tkinter import ttk, messagebox
from recipe_datas import recipes
import json

#-----------------------------------------
#データ管理
ingredients = []
filtered_recipes = []
ingredient_vars = []

#-----------------------------------------
#画面切り替え
def back_to_menu():
    """メニュー画面に戻る"""
    ingredient_frame.pack_forget()
    recipe_frame.pack_forget()
    menu_frame.pack(expand=True, pady=(0, 180))

def register_ingredients():
    """食材の登録に進む"""
    menu_frame.pack_forget()
    ingredient_frame.pack()

def choose_recipes():
    """レシピの選定に進む"""
    menu_frame.pack_forget()
    show_recipes()
    recipe_frame.pack()

#食材管理関連
def save_ingredients():
    """食材をjsonファイルに保存する"""
    with open("ingredients.json", "w", encoding="utf-8") as f:
        json.dump(ingredients, f, ensure_ascii=False)

def refresh_ingredient_list():
    """食材リストを６列で表示する"""
    global ingredient_vars
    ingredient_vars = []

    for widget in ingredient_list_frame.winfo_children():
        widget.destroy()

    for index, ingredient in enumerate(ingredients):
        var = tk.BooleanVar()
        ingredient_vars.append(var)

        check = tk.Checkbutton(ingredient_list_frame,
                               text=ingredient,
                               variable=var,
                               font=("メイリオ", 12),
                               bg="#FFF9EF",
                               activebackground="#FFF9EF")
        check.grid(row=index // 6,
                   column=index % 6,
                   sticky="w",
                   padx=10,
                   pady=5)

    ingredient_list_frame.update_idletasks()

    canvas_width = ingredient_canvas.winfo_reqwidth()
    frame_width = ingredient_list_frame.winfo_reqwidth()

    x_position = max(0, (canvas_width - frame_width) // 2)

    ingredient_canvas.coords(ingredient_canvas_window,
                             x_position, 0)

    content_width = max(canvas_width, x_position + frame_width)
    frame_height = ingredient_list_frame.winfo_reqheight()
    
    ingredient_canvas.configure(
        scrollregion=(0, 0, content_width, frame_height))
    
    ingredient_canvas.xview_moveto(0)

def add_ingredient():
    """入力された食材を登録する"""
    ingredient = entry1.get().strip()

    if not ingredient:
        return
    
    if ingredient in ingredients:
        messagebox.showwarning("登録エラー", "この食材はすでに登録されています。")
        return

    if len(ingredients) >= 48:
        messagebox.showwarning("登録エラー", "食材は最大48品目まで登録できます。")
        return
    
    ingredients.append(ingredient)
    entry1.delete(0, tk.END)
    refresh_ingredient_list()
    save_ingredients()

def delete_ingredient():
    """選択した食材を削除する"""
    for index in reversed(range(len(ingredients))):
        if ingredient_vars[index].get():
            ingredients.pop(index)

    refresh_ingredient_list()
    ingredient_canvas.xview_moveto(0)
    save_ingredients()

def load_ingredients():
    """保存済み食材をアプリ起動時に復元する"""
    global ingredients
    try:
        with open("ingredients.json", "r", encoding="utf-8") as f:
            ingredients = json.load(f)

        refresh_ingredient_list()
        
    except FileNotFoundError:
        ingredients = []




#レシピ管理関連
def show_recipes():
    """選択したジャンルに応じてレシピを表示する"""
    selected_category = category.get()
    recipe_listbox.delete(0, tk.END)
    filtered_recipes.clear()
    for recipe in recipes:
        if selected_category == recipe["category"] and all(item in ingredients for item in recipe["ingredients"]):
            filtered_recipes.append(recipe)
    for recipe in filtered_recipes:
        recipe_listbox.insert(tk.END, recipe["name"])



def show_recipe_detail():
    """選択したレシピを取得する"""
    selected = recipe_listbox.curselection()
    
    if not selected:
        return
    
    index = selected[0]
    selected_recipe = filtered_recipes[index]

    recipe_name_label.config(text=selected_recipe["name"])

    recipe_ingredients = selected_recipe["ingredients"]
    instructions = selected_recipe["instructions"]

    recipe_ingredients_label.config(
        text="、".join(recipe_ingredients),
        fg="#514438")

    instruction_text = "\n".join(
        f"{i}. {step}"
        for i, step in enumerate(instructions, 1)
    )

    recipe_instructions_label.config(
        text=instruction_text,
        fg="#514438")

    recipe_frame.pack_forget()
    detail_frame.pack()

def back_to_recipes():
    """レシピ一覧に戻る"""
    detail_frame.pack_forget()
    recipe_frame.pack()
   

#-----------------------------------------
#ウィンドウ・画面作成
root = tk.Tk()
root.geometry("1200x900")
root.resizable(False, False)
root.configure(bg="#FFF9EF")

#-----------------------------------------
#ttkスタイル設定
style = ttk.Style()
style.theme_use("clam")

#メニューボタン
style.configure("Custom.TButton",
                font=("メイリオ", 16),
                padding=(30, 25),
                background="#B94A3A",
                foreground="white")

# 戻るボタン：ハーブグリーン
style.configure("Back.TButton",
                font=("メイリオ", 11),
                padding=(15, 5),
                background="#71875A",
                foreground="white")

# レシピ選択画面用ボタン
style.configure("Recipe.TButton",
                font=("メイリオ", 13),
                padding=(15, 5),
                background="#B94A3A",
                foreground="white")

style.map("Recipe.TButton",
          background=[("active", "#D66A55"),
                      ("pressed", "#92382D")])

#マウス操作時
style.map("Custom.TButton",
          background=[("active", "#D66A55"),
                      ("pressed", "#92382D")])

#-----------------------------------------
menu_frame = tk.Frame(root,
                      bg="#FFF9EF")

#-----------------------------------------
#食材登録関連
ingredient_frame = tk.Frame(root,
                            bg="#FFF9EF")
lbl3 = tk.Label(ingredient_frame,
                text="食材登録",
                font=("メイリオ", 24, "bold"),
                bg="#FFF9EF",
                fg="#B94A3A")
btn5 = ttk.Button(ingredient_frame,
                  text="食材を登録する",
                  padding=(15, 5),
                  command=add_ingredient,
                  style="Custom.TButton")
entry1 = tk.Entry(ingredient_frame,
                  font=("メイリオ", 15),
                  width=15)
entry1.bind("<Return>", lambda event: add_ingredient())
lbl5 = tk.Label(ingredient_frame,
                text="食材リスト",
                bg="#FFF9EF",
                fg="#71875A",
                font=("メイリオ", 14, "bold"))
ingredient_canvas_frame = tk.Frame(ingredient_frame,
                                   bg="#FFF9EF")
ingredient_canvas = tk.Canvas(ingredient_canvas_frame,
                              width=1100,
                              height=330,
                              bg="#FFF9EF",
                              highlightthickness=0)
ingredient_scrollbar = tk.Scrollbar(ingredient_canvas_frame,
                                    orient="horizontal",
                                    command=ingredient_canvas.xview,
                                    bg="#FFF9EF",
                                    troughcolor="#E8B94F",
                                    activebackground="#B94A3A")

ingredient_canvas.configure(
    xscrollcommand=ingredient_scrollbar.set)
ingredient_list_frame = tk.Frame(ingredient_canvas,
                                 bg="#FFF9EF")
ingredient_canvas_window = ingredient_canvas.create_window((0,0),
                                window=ingredient_list_frame,
                                anchor="nw")

ingredient_canvas.pack(side="top")
ingredient_scrollbar.pack(side="bottom", fill="x")
btn6 = ttk.Button(ingredient_frame,
                  text="選択した食材を削除",
                  padding=(15, 5),
                  command=delete_ingredient,
                  style="Custom.TButton")
btn3 = ttk.Button(ingredient_frame,
                  text="戻る",
                  command=back_to_menu,
                  style="Back.TButton")


lbl3.pack(pady=20)
entry1.pack(pady=10)
btn5.pack(pady=10)
lbl5.pack(pady=10)
ingredient_canvas_frame.pack(pady=10)
btn6.pack(pady=10)
btn3.pack(pady=(10, 20))


#-----------------------------------------
#レシピ選定関連
recipe_frame = tk.Frame(root, bg="#FFF9EF")
lbl4 = tk.Label(recipe_frame, text="レシピ選定",
                font=("メイリオ", 24, "bold"),
                bg="#FFF9EF",
                fg="#B94A3A")
category = tk.StringVar()
category.set("和食")
category_frame = tk.Frame(recipe_frame, bg="#FFF9EF")
radio1 = tk.Radiobutton(category_frame,
                        text="和食",
                        variable=category,
                        value="和食",
                        bg="#FFF9EF",
                        fg="#514438",
                        activebackground="#FFF9EF",
                        font=("メイリオ", 16))

radio2 = tk.Radiobutton(category_frame,
                        text="洋食",
                        variable=category,
                        value="洋食",
                        bg="#FFF9EF",
                        fg="#514438",
                        activebackground="#FFF9EF",
                        font=("メイリオ", 16))

radio3 = tk.Radiobutton(category_frame,
                        text="中華",
                        variable=category,
                        value="中華",
                        bg="#FFF9EF",
                        fg="#514438",
                        activebackground="#FFF9EF",
                        font=("メイリオ", 16))

btn7 = ttk.Button(recipe_frame,
                 text="レシピを表示",
                 command=show_recipes,
                 style="Recipe.TButton")

recipe_listbox = tk.Listbox(
    recipe_frame,
    font=("メイリオ", 16),
    width=30,
    height=12,
    bg="white",
    fg="#514438",
    selectbackground="#E8B94F",
    selectforeground="#514438")

btn8 = ttk.Button(recipe_frame,
                 text="詳細を見る",
                 command=show_recipe_detail,
                 style="Recipe.TButton")

btn4 = ttk.Button(recipe_frame,
                 text="戻る",
                 command=back_to_menu,
                 style="Back.TButton")

lbl4.pack(pady=(30, 25))
radio1.pack(side="left", padx=15)
radio2.pack(side="left", padx=15)
radio3.pack(side="left", padx=15)
category_frame.pack(pady=10)
btn7.pack(pady=(10, 10))
recipe_listbox.pack(pady=(10, 15))
btn8.pack(pady=(5, 10))
btn4.pack(pady=(20, 30))

#-----------------------------------------
#レシピ詳細関連
detail_frame = tk.Frame(root, bg="#FFF9EF")
lbl6 = tk.Label(detail_frame,
                text="レシピ詳細",
                font=("メイリオ", 24, "bold"),
                bg="#FFF9EF",
                fg="#B94A3A")
recipe_name_label = tk.Label(detail_frame,
                             text="レシピ名",
                             font=("メイリオ", 22, "bold"),
                             bg="#FFF9EF",
                             fg="#B94A3A")
recipe_ingredients_title = tk.Label(
    detail_frame,
    text="材料",
    font=("メイリオ", 16, "bold"),
    bg="#FFF9EF",
    fg="#71875A")
recipe_ingredients_label = tk.Label(
    detail_frame,
    text="",
    font=("メイリオ", 16),
    bg="#FFF9EF",
    fg="#514438")
recipe_instructions_title = tk.Label(
    detail_frame,
    text="作り方",
    font=("メイリオ", 16, "bold"),
    bg="#FFF9EF",
    fg="#71875A")
recipe_instructions_label = tk.Label(
    detail_frame,
    text="",
    font=("メイリオ", 16),
    bg="#FFF9EF",
    fg="#514438",
    justify="left",
    anchor="w")
btn9 = ttk.Button(detail_frame,
                 text="戻る",
                 command=back_to_recipes,
                 style="Back.TButton")


lbl6.pack(pady=(30, 20))
recipe_name_label.pack(pady=(10, 30))
recipe_ingredients_title.pack(pady=(10, 5))
recipe_ingredients_label.pack(pady=(10, 5))
recipe_instructions_title.pack(pady=(10, 5))
recipe_instructions_label.pack(pady=(20, 10))
btn9.pack(pady=(30, 30))

#-----------------------------------------
lbl1 = tk.Label(menu_frame,
                text="レシピ提案アプリ",
                font=("メイリオ", 24, "bold"),
                bg="#FFF9EF",
                fg="#B94A3A")
button_frame = tk.Frame(menu_frame, bg="#FFF9EF")
btn1 = ttk.Button(menu_frame,
                  text="食材の登録に進む",
                  command=register_ingredients,
                  style="Custom.TButton")
btn2 = ttk.Button(menu_frame,
                  text="レシピの選定に進む",
                  command=choose_recipes,
                  style="Custom.TButton")

#-----------------------------------------
lbl1.pack(pady=(0, 40))
button_frame.pack(pady=10)
btn1.pack(in_=button_frame, side="left", padx=20)
btn2.pack(in_=button_frame, side="left", padx=20)

load_ingredients()

menu_frame.pack(expand=True, pady=(0, 180))

tk.mainloop()