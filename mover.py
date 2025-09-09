#!/usr/bin/env python3
import os
import json

# -------- CONFIG --------
# directory where your JSON files live
JSON_DIR = "moves"


# -------- LOADER --------
def load_forest(json_dir):
    forest = {}
    for fn in os.listdir(json_dir):
        if not fn.endswith(".json"):
            continue
        path = os.path.join(json_dir, fn)
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        root_move = data["move"]
        forest[root_move] = data
    return forest


# -------- HELPERS --------
def find_child(node, move):
    for child in node.get("children", []):
        if child["move"] == move:
            return child
    return None


def most_common_reply(node):
    if not node["children"]:
        return None
    return node["children"][0]  # already sorted by count


def interactive_session(forest):
    side = input("Do you have White or Black? ").strip().lower()
    if side not in ("white", "black"):
        print("Please answer 'White' or 'Black'.")
        return

    if side == "white":
        # ask for White's first move (your move)
        my_move = input("Your first move as White: ").strip()
        if my_move not in forest:
            print(f"Move {my_move} not found in opening book.")
            return
        node = forest[my_move]
        print(f"Book accepted. Waiting for Black's reply...")

        while True:
            opp_move = input("Black's move: ").strip()
            child = find_child(node, opp_move)
            if not child:
                print(f"Black move {opp_move} not found in book. End of line.")
                break
            node = child

            reply = most_common_reply(node)
            if not reply:
                print("Book line ends here. You're in uncharted territory.")
                break
            print(f"Book suggests you play: {reply['move']}")

            my_move = input("Your move (press Enter to accept book suggestion): ").strip()
            if my_move == "":
                my_move = reply["move"]
                print(f"You played: {my_move}")
            elif my_move != reply["move"]:
                # allow deviation
                child = find_child(node, my_move)
                if not child:
                    print(f"Your move {my_move} not found in book. End of line.")
                    break
                node = child
            else:
                node = reply

    else:  # side == "black"
        opp_move = input("White's first move: ").strip()
        if opp_move not in forest:
            print(f"Move {opp_move} not found in opening book.")
            return
        node = forest[opp_move]
        reply = most_common_reply(node)
        if not reply:
            print("Book line ends immediately (no reply).")
            return
        print(f"Book suggests you reply: {reply['move']}")

        while True:
            my_move = input("Your move as Black (press Enter to accept suggestion): ").strip()
            if my_move == "":
                my_move = reply["move"]
                print(f"You played: {my_move}")
                node = reply
            elif my_move != reply["move"]:
                child = find_child(node, my_move)
                if not child:
                    print(f"Your move {my_move} not found in book. End of line.")
                    break
                node = child
            else:
                node = reply

            opp_move = input("White's move: ").strip()
            child = find_child(node, opp_move)
            if not child:
                print(f"White move {opp_move} not found in book. End of line.")
                break
            node = child

            reply = most_common_reply(node)
            if not reply:
                print("Book line ends here. You're in uncharted territory.")
                break
            print(f"Book suggests you reply: {reply['move']}")


# -------- MAIN --------
def main():
    forest = load_forest(JSON_DIR)
    interactive_session(forest)


if __name__ == "__main__":
    main()
