def is_shore_safe(missionaries, cannibals):
    if missionaries < 0 or missionaries > 3 or cannibals < 0 or cannibals > 3:
        return False
    if missionaries > 0 and missionaries < cannibals:
        return False
    if (3 - missionaries) > 0 and (3 - missionaries) < (3 - cannibals):
        return False
    return True

def get_possible_moves(missionaries, cannibals, boat_on_left):
    valid_transitions = []
    boat_options = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    for m_to_move, c_to_move in boat_options:
        if boat_on_left:
            new_m, new_c, new_boat = missionaries - m_to_move, cannibals - c_to_move, False
        else:
            new_m, new_c, new_boat = missionaries + m_to_move, cannibals + c_to_move, True
        if is_shore_safe(new_m, new_c):
            valid_transitions.append((new_m, new_c, new_boat))
    return valid_transitions

def find_solution(m, c, boat_on_left, visited_states, history):
    current_state = (m, c, boat_on_left)
    if current_state == (0, 0, False):
        return history + [current_state]
    visited_states.add(current_state)
    for next_m, next_c, next_boat in get_possible_moves(m, c, boat_on_left):
        if (next_m, next_c, next_boat) not in visited_states:
            path = find_solution(next_m, next_c, next_boat, visited_states, history + [current_state])
            if path:
                return path
    visited_states.remove(current_state)
    return None

initial_m, initial_c, boat_starts_left = 3, 3, True
final_path = find_solution(initial_m, initial_c, boat_starts_left, set(), [])

if final_path:
    print("Missionaries | Cannibals | Boat on Left Shore")
    for m, c, boat in final_path:
        print(f"{m}            | {c}         | {boat}")