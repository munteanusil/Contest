import copy

# Lista cu scorurile participanților: fiecare element = [P1, P2, P3]
contest_scores = []

# Istoricul pentru operația de undo
history = []


def save_state():
    """
    Salvează o copie a stării curente în history.
    Folosim deepcopy ca să nu se modifice lista veche când schimbăm scorurile.
    """
    history.append(copy.deepcopy(contest_scores))


def get_all_participants_with_avg():
    """
    Returnează o listă de tuple:
    (index_participant, [p1, p2, p3], medie)
    Nu modifică nimic.
    """
    result = []
    for i, scores in enumerate(contest_scores):
        avg = sum(scores) / 3
        result.append((i, scores, avg))
    return result


def add_new_participant(p1_score: int, p2_score: int, p3_score: int, position: int = -1):
    """
    Adaugă un nou participant.
    - Dacă position == -1: adaugă la final.
    - Altfel inserează la poziția dată.
    Returnează (ok: bool, mesaj: str).
    """
    save_state()
    scores = [p1_score, p2_score, p3_score]

    if position == -1:
        contest_scores.append(scores)
        return True, f"Added new participant with scores {scores} at the end."
    elif 0 <= position <= len(contest_scores):
        contest_scores.insert(position, scores)
        return True, f"Inserted new participant with scores {scores} at position {position}."
    else:
        # anulăm salvarea din history dacă operația e invalidă
        history.pop()
        return False, f"Error: Invalid position {position}. List size is {len(contest_scores)}."


def remove_scores(start_pos: int, end_pos: int):
    """
    Șterge participanții din intervalul [min(start_pos, end_pos), max(start_pos, end_pos)].
    Returnează (ok: bool, mesaj: str).
    """
    save_state()

    start = min(start_pos, end_pos)
    end = max(start_pos, end_pos)

    if start < 0 or end >= len(contest_scores) or start > end:
        history.pop()
        return False, f"Error: Invalid range [{start_pos}, {end_pos}]. List size is {len(contest_scores)}."

    for i in range(end, start - 1, -1):
        del contest_scores[i]

    return True, f"Removed participants from position {start} to {end}."


def replace_score(participant_index: int, problem_index: int, new_score: int):
    """
    Înlocuiește scorul P1 / P2 / P3 pentru un participant.
    - participant_index = poziția participantului (0,1,2,...)
    - problem_index = 1, 2 sau 3 (P1, P2, P3)
    Returnează (ok: bool, mesaj: str).
    """
    save_state()

    if not (0 <= participant_index < len(contest_scores)):
        history.pop()
        return False, f"Error: Invalid participant position {participant_index}."

    if not (1 <= problem_index <= 3):
        history.pop()
        return False, f"Error: Invalid problem index P{problem_index}."

    p_col = problem_index - 1
    contest_scores[participant_index][p_col] = new_score
    return True, f"Replaced P{problem_index} score for participant {participant_index} with {new_score}."


def get_filtered_participants(filter_rule: str):
    """
    Aplică filtrul pentru 'list':
    - ""            -> toți participanții
    - "sorted"      -> sortează descrescător după medie
    - "< 10", "= 8", "> 5" -> filtrare după medie
    Returnează (ok: bool, mesaj: str, lista_rezultate: list[(index, [p1,p2,p3], medie)])
    """
    if not contest_scores:
        return False, "No participants to display.", []

    participants = get_all_participants_with_avg()

    rule = filter_rule.strip().lower()

    # list sorted
    if rule == "sorted":
        participants.sort(key=lambda x: x[2], reverse=True)
        return True, "Participants sorted by decreasing average score:", participants

    # list < 10   list = 8   list > 5
    if rule:
        parts = rule.split()
        if len(parts) == 2 and parts[0] in ["<", "=", ">"]:
            op, value_str = parts
            try:
                value = float(value_str)
            except ValueError:
                return False, "Error: value must be a number.", []

            filtered = []
            for index, scores, avg in participants:
                if op == "<" and avg < value:
                    filtered.append((index, scores, avg))
                elif op == "=" and avg == value:
                    filtered.append((index, scores, avg))
                elif op == ">" and avg > value:
                    filtered.append((index, scores, avg))

            return True, f"Participants with average score {op} {value}:", filtered

        # dacă formatul nu se potrivește
        return False, "Error: Invalid filter rule. Use 'sorted' or '< value', '= value', '> value'.", []

    # list simplu
    return True, "All participants:", participants


def undo_last_operation():
    """
    Reface ultima modificare a datelor (undo).
    Returnează (ok: bool, mesaj: str).
    """
    global contest_scores

    if history:
        contest_scores = history.pop()
        return True, "Last operation successfully undone."
    else:
        return False, "Undo failed: No previous operations."
