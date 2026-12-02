import random

def number_guessing_game():
  # 1から100までのランダムな整数を生成 [0.6.1]
  answer = random.randint(1, 10)
  tries = 0

  print("=== 数当てゲームを始めます ===")
  print("1から10までの数字を当ててください")

  while True:
    answer = random.randint(1, 10)
      for i in range(1, 11):
          if guess == 0:
              break
          if guess < answer:
              print("もっと大きいです\n")
          elif guess > answer:
              print("もっと小さいです\n")
          else:
              print(f"正解です！ 答えは {answer} でした。")
              print(f"試行回数は {tries} 回でした。")
    except ValueError:
          print("半角の整数を入力してください。\n")

if __name__ == "__main__":
  number_guessing_game()
