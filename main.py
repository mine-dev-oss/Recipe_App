#インポート
import tkinter as tk
from recipe_datas import recipes
import json

#-----------------------------------------
#データ管理
ingredients = []
filtered_recipes = []

#-----------------------------------------
#画面切り替え
def back_to_menu():
    """メニュー画面に戻る"""
    ingredient_frame.pack_forget()
    recipe_frame.pack_forget()
    menu_frame.pack()

def register_ingredients():
    """食材の登録に進む"""
    menu_frame.pack_forget()
    ingredient_frame.pack()

def choose_recipies():
    """レシピの選定に進む"""
    menu_frame.pack_forget()
    recipe_frame.pack()

#食材管理関連
def save_ingredients():
    """食材をjsonファイルに保存する"""
    with open("ingredients.json", "w", encoding="utf-8") as f:
        json.dump(ingredients, f, ensure_ascii=False)

def add_ingredient():
    """入力された食材を登録する"""
    ingredient = entry1.get().strip()
    if ingredient:
        ingredients.append(ingredient)
        entry1.delete(0, tk.END)
        ingredient_listbox.insert(tk.END, ingredient)
        save_ingredients()

def delete_ingredient():
    """選択した食材を削除する"""
    selected = ingredient_listbox.curselection()
    if selected:
        for index in reversed(selected):
            ingredient_listbox.delete(index)
            ingredients.pop(index)
        
        save_ingredients()

def load_ingredients():
    """保存済み食材をアプリ起動時に復元する"""
    global ingredients
    try:
        with open("ingredients.json", "r", encoding="utf-8") as f:
            ingredients = json.load(f)

        for ingredient in ingredients:
            ingredient_listbox.insert(tk.END, ingredient)
            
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

    recipe_ingredients_label.config(text=recipe_ingredients)
    recipe_instructions_label.config(text=instructions)

    recipe_frame.pack_forget()
    detail_frame.pack()

def back_to_recipes():
    """レシピ一覧に戻る"""
    detail_frame.pack_forget()
    recipe_frame.pack()
   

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
btn3 = tk.Button(ingredient_frame,
                 text="戻る",
                 command=back_to_menu)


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
btn8 = tk.Button(recipe_frame,
                 text="詳細を見る",
                 command=show_recipe_detail)
btn4 = tk.Button(recipe_frame,
                 text="戻る",
                 command=back_to_menu)

lbl4.pack()
radio1.pack()
radio2.pack()
radio3.pack()
btn7.pack()
recipe_listbox.pack()
btn8.pack()
btn4.pack()

#-----------------------------------------
#レシピ詳細関連
detail_frame = tk.Frame(root)
lbl6 = tk.Label(detail_frame, text="レシピ詳細")
recipe_name_label = tk.Label(detail_frame, text="レシピ名")
recipe_ingredients_label = tk.Label(detail_frame, text="材料")
recipe_instructions_label = tk.Label(detail_frame, text="作り方")
btn9 = tk.Button(detail_frame,
                 text="戻る",
                 command=back_to_recipes)


lbl6.pack()
recipe_name_label.pack()
recipe_ingredients_label.pack()
recipe_instructions_label.pack()
btn9.pack()


#-----------------------------------------
lbl1 = tk.Label(menu_frame, text="レシピ提案アプリ")
btn1 = tk.Button(menu_frame,
                 text="食材の登録に進む",
                 command=register_ingredients)
btn2 = tk.Button(menu_frame,
                 text="レシピの選定に進む", 
                 command=choose_recipies)

#-----------------------------------------


#-----------------------------------------
lbl1.pack()
btn1.pack()
btn2.pack()

load_ingredients()

menu_frame.pack()

tk.mainloop()