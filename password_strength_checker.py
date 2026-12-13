import re

def check_password_strength(password):
    score = 0
    feedback= []

    if len(password) >=8:
           score += 1
    else:
           feedback.append("The password must contain at least 8 characters.")

    if re.search(r"[A-Z]", password):
           score += 1
    else:
           feedback.append("The password must contain at least one capital letter.")

    if re.search(r"[0-9]", password) :
           score += 1
    else:
           feedback.append("The password must contain at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
           score += 1
    else:
           feedback.append("The password must contain at least one special character (e.g. !,@.#).")

    return score, feedback

while True:
      user_pass = input("\n Enter a password for verification")
      score, tips = check_password_strength(user_pass)

      print(f"Security score: {score}/4")

      if score== 4:
        print("Valid. Verification is complete.")
        break

      else:
        print("The password is weak. Follow the instructions and try again.")
        for tip in tips:
           print("-", tip) 
