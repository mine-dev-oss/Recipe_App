recipes = [
    {"name": "親子丼",
     "category": "和食",
     "ingredients": ["鶏肉", "卵", "玉ねぎ"],
     "instructions": "材料を煮て、卵でとじる"},
    {"name": "カレーライス",
          "category": "洋食",
          "ingredients": ["お肉", "じゃがいも", "にんじん", "玉ねぎ", "カレールゥ"],
          "instructions": "材料を炒めて、水を入れ沸騰したらカレールゥを入れる"},
    {"name": "麻婆豆腐",
         "category": "中華",
         "ingredients": ["麻婆豆腐のもと", "豆腐", "ネギ"],
         "instructions": "材料を炒めて、麻婆豆腐のもとを入れる"},
    {"name": "しょうが焼き",
         "category": "和食",
         "ingredients": ["豚肉", "玉ねぎ"],
         "instructions": "材料を炒めて、たれを絡ませる"},
    {"name": "オムライス",
         "category": "洋食",
         "ingredients": ["卵", "玉ねぎ", "ベーコン"],
         "instructions": "ケチャップライスを作り、卵で包む"},
    {"name": "チンジャオロース",
         "category": "中華",
         "ingredients": ["牛肉", "たけのこ", "ピーマン"],
         "instructions": "材料を炒めて、たれを絡ませる"}

]

# {"name": "",
#          "category": "",
#          "ingredients": [""],
#          "instructions": ""}

# 1. 処理の流れ
# 例えば、ユーザーが「和食」を選択した場合、
# 1. ユーザーが選択したカテゴリーを変数 selected_category に格納する。
# 2. recipes の中身を for 文で1つずつ取り出す。
# 3. 各レシピの category と selected_category を比較する。
# 4. 一致したレシピの情報を表示する。

# selected_category = "和食"

# for recipe in recipes:
#     if recipe["category"] == selected_category:
#         print(recipe["name"])