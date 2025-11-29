from functions import (
    add_new_participant,
    remove_scores,
    replace_score,
    get_filtered_participants,
    undo_last_operation,
    get_all_participants_with_avg,
)


def print_scores(participants, title="Current Contest Scores"):
    """
    Afișează o listă de participanți: (index, [p1,p2,p3], medie)
    """
    print(f"\n--- {title} ---")
    if not participants:
        print("No participants recorded yet.")
        return

    print(f"{'Participant':<12}{'P1 Score':>10}{'P2 Score':>10}{'P3 Score':>10}{'Avg Score':>10}")
    print("-" * 52)
    for index, scores, avg in participants:
        print(f"{index:<12}{scores[0]:>10}{scores[1]:>10}{scores[2]:>10}{avg:>10.2f}")
    print("-" * 52)


def handle_add(tokens):
    # add 3 8 10
    if len(tokens) != 4:
        print("Usage: add <p1> <p2> <p3>")
        return
    try:
        p1 = int(tokens[1])
        p2 = int(tokens[2])
        p3 = int(tokens[3])
    except ValueError:
        print("Scores must be integers.")
        return

    ok, msg = add_new_participant(p1, p2, p3, -1)
    print(msg)


def handle_insert(tokens):
    # insert 10 10 9 at 5
    # (am ales formatul clar: 'insert <p1> <p2> <p3> at <pos>')
    if len(tokens) != 7 or tokens[5].lower() != "at":
        print("Usage: insert <p1> <p2> <p3> at <position>")
        return
    try:
        p1 = int(tokens[1])
        p2 = int(tokens[2])
        p3 = int(tokens[3])
        pos = int(tokens[6])
    except ValueError:
        print("Scores and position must be integers.")
        return

    ok, msg = add_new_participant(p1, p2, p3, pos)
    print(msg)


def handle_remove(tokens):
    # remove 7 to 3
    if len(tokens) != 4 or tokens[2].lower() != "to":
        print("Usage: remove <start> to <end>")
        return
    try:
        start = int(tokens[1])
        end = int(tokens[3])
    except ValueError:
        print("Positions must be integers.")
        return

    ok, msg = remove_scores(start, end)
    print(msg)


def handle_replace(tokens):
    # replace 4 P2 with 5
    if len(tokens) != 5 or tokens[3].lower() != "with":
        print("Usage: replace <participant_index> P<1|2|3> with <new_score>")
        return

    try:
        participant_index = int(tokens[1])
        p_str = tokens[2].upper()  # P1, P2, P3
        if not p_str.startswith("P"):
            print("Usage: replace <participant_index> P<1|2|3> with <new_score>")
            return
        problem_index = int(p_str[1:])
        new_score = int(tokens[4])
    except ValueError:
        print("Indices and scores must be integers.")
        return

    ok, msg = replace_score(participant_index, problem_index, new_score)
    print(msg)


def handle_list(tokens):
    """
    list
    list sorted
    list < 10
    list = 8
    list > 9
    """
    if len(tokens) == 1:
        # list simplu
        ok, msg, data = get_filtered_participants("")
    else:
        # list cu regulă
        rule = " ".join(tokens[1:])
        ok, msg, data = get_filtered_participants(rule)

    if not ok:
        print(msg)
        return

    if not data:
        print(msg)
        print("No participants match the criteria.")
        return

    print_scores(data, msg)


def handle_undo():
    ok, msg = undo_last_operation()
    print(msg)
    if ok:
        # după undo arătăm situația curentă
        data = get_all_participants_with_avg()
        print_scores(data, "Current Contest Scores after UNDO")


def show_help():
    print("""
Available commands:
  add <p1> <p2> <p3>
      - Add a new participant at the end.
        Example: add 3 8 10

  insert <p1> <p2> <p3> at <position>
      - Insert a new participant at the given position.
        Example: insert 10 10 9 at 2

  remove <start> to <end>
      - Remove participants between positions start and end (inclusive).
        Example: remove 0 to 3

  replace <participant_index> P<1|2|3> with <new_score>
      - Replace the score of P1/P2/P3 for a participant.
        Example: replace 4 P2 with 5

  list
      - Show all participants.

  list sorted
      - Show participants sorted by decreasing average score.

  list < value / list = value / list > value
      - Show participants filtered by average score.
        Example: list < 7

  undo
      - Undo last data-modifying operation.

  help
      - Show this help.

  exit
      - Quit the program.
""")


def run_console():
    print("=== Contest Manager ===")
    show_help()

    while True:
        command = input("\nCommand> ").strip()
        if not command:
            continue

        tokens = command.split()
        cmd = tokens[0].lower()

        if cmd == "add":
            handle_add(tokens)
        elif cmd == "insert":
            handle_insert(tokens)
        elif cmd == "remove":
            handle_remove(tokens)
        elif cmd == "replace":
            handle_replace(tokens)
        elif cmd == "list":
            handle_list(tokens)
        elif cmd == "undo":
            handle_undo()
        elif cmd == "help":
            show_help()
        elif cmd == "exit":
            print("Goodbye!")
            break
        else:
            print("Unknown command. Type 'help' to see available commands.")
