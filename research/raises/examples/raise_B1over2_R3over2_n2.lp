\ Pure-equilibrium feasibility; integer-scaled payoffs.
Minimize
 obj: 0 x_1_check
Subject To
 one_x_1: + 1 x_1_check + 1 x_1_bet_fold + 1 x_1_bet_call = 1
 one_y_1: + 1 y_1_fold + 1 y_1_call + 1 y_1_raise = 1
 prefix_x_1_0: - 1 x_1_check + 1 px_1_check = 0
 prefix_x_1_1: - 1 x_1_bet_fold + 1 px_1_bet_fold = 0
 prefix_x_1_2: - 1 x_1_bet_call + 1 px_1_bet_call = 0
 prefix_y_1_0: - 1 y_1_fold + 1 py_1_fold = 0
 prefix_y_1_1: - 1 y_1_call + 1 py_1_call = 0
 prefix_y_1_2: - 1 y_1_raise + 1 py_1_raise = 0
 one_x_2: + 1 x_2_check + 1 x_2_bet_fold + 1 x_2_bet_call = 1
 one_y_2: + 1 y_2_fold + 1 y_2_call + 1 y_2_raise = 1
 prefix_x_2_0: - 1 x_2_check - 1 px_1_check + 1 px_2_check = 0
 prefix_x_2_1: - 1 x_2_bet_fold - 1 px_1_bet_fold + 1 px_2_bet_fold = 0
 prefix_x_2_2: - 1 x_2_bet_call - 1 px_1_bet_call + 1 px_2_bet_call = 0
 prefix_y_2_0: - 1 y_2_fold - 1 py_1_fold + 1 py_2_fold = 0
 prefix_y_2_1: - 1 y_2_call - 1 py_1_call + 1 py_2_call = 0
 prefix_y_2_2: - 1 y_2_raise - 1 py_1_raise + 1 py_2_raise = 0
 lower_bound_1_0_hi: + 2 x_1_check + 2 x_1_bet_fold + 2 x_1_bet_call + 1 lower_1
     - 2 px_2_check - 2 px_2_bet_fold - 2 px_2_bet_call <= 0
 lower_bound_1_1_hi: + 2 x_1_check + 3 x_1_bet_fold + 3 x_1_bet_call + 1 lower_1
     - 2 px_2_check - 3 px_2_bet_fold - 3 px_2_bet_call <= 0
 lower_bound_1_2_hi: + 2 x_1_check - 3 x_1_bet_fold + 6 x_1_bet_call + 1 lower_1
     - 2 px_2_check + 3 px_2_bet_fold - 6 px_2_bet_call <= 0
 lower_bound_2_0_hi: + 2 x_2_check + 2 x_2_bet_fold + 2 x_2_bet_call + 1 lower_2
     + 4 px_1_check - 2 px_2_check - 2 px_2_bet_fold - 2 px_2_bet_call <= 0
 lower_bound_2_1_hi: + 2 x_2_check + 3 x_2_bet_fold + 3 x_2_bet_call + 1 lower_2
     + 4 px_1_check + 6 px_1_bet_fold + 6 px_1_bet_call - 2 px_2_check
     - 3 px_2_bet_fold - 3 px_2_bet_call <= 0
 lower_bound_2_2_hi: + 2 x_2_check - 3 x_2_bet_fold + 6 x_2_bet_call + 1 lower_2
     + 4 px_1_check + 12 px_1_bet_call - 2 px_2_check + 3 px_2_bet_fold
     - 6 px_2_bet_call <= 0
 upper_bound_1_0_hi: + 2 y_1_fold + 2 y_1_call + 2 y_1_raise - 1 upper_1
     - 2 py_2_fold - 2 py_2_call - 2 py_2_raise <= 0
 upper_bound_1_1_hi: - 2 y_1_fold + 3 y_1_call + 3 y_1_raise - 1 upper_1
     + 2 py_2_fold - 3 py_2_call - 3 py_2_raise <= 0
 upper_bound_1_2_hi: - 2 y_1_fold + 3 y_1_call + 6 y_1_raise - 1 upper_1
     + 2 py_2_fold - 3 py_2_call - 6 py_2_raise <= 0
 upper_bound_2_0_hi: + 2 y_2_fold + 2 y_2_call + 2 y_2_raise - 1 upper_2
     + 4 py_1_fold + 4 py_1_call + 4 py_1_raise - 2 py_2_fold
     - 2 py_2_call - 2 py_2_raise <= 0
 upper_bound_2_1_hi: - 2 y_2_fold + 3 y_2_call + 3 y_2_raise - 1 upper_2
     + 6 py_1_call + 2 py_2_fold - 3 py_2_call - 3 py_2_raise <= 0
 upper_bound_2_2_hi: - 2 y_2_fold + 3 y_2_call + 6 y_2_raise - 1 upper_2
     + 6 py_1_call + 12 py_1_raise + 2 py_2_fold - 3 py_2_call
     - 6 py_2_raise <= 0
 zero_duality_gap_hi: - 1 lower_1 - 1 lower_2 + 1 upper_1 + 1 upper_2 <= 0
Bounds
 0 <= x_1_check <= 1
 0 <= x_1_bet_fold <= 1
 0 <= x_1_bet_call <= 1
 0 <= x_2_check <= 1
 0 <= x_2_bet_fold <= 1
 0 <= x_2_bet_call <= 1
 0 <= y_1_fold <= 1
 0 <= y_1_call <= 1
 0 <= y_1_raise <= 1
 0 <= y_2_fold <= 1
 0 <= y_2_call <= 1
 0 <= y_2_raise <= 1
 -6 <= lower_1 <= 6
 -6 <= lower_2 <= 6
 -6 <= upper_1 <= 6
 -6 <= upper_2 <= 6
 0 <= px_1_check <= 2
 0 <= px_1_bet_fold <= 2
 0 <= px_1_bet_call <= 2
 0 <= px_2_check <= 2
 0 <= px_2_bet_fold <= 2
 0 <= px_2_bet_call <= 2
 0 <= py_1_fold <= 2
 0 <= py_1_call <= 2
 0 <= py_1_raise <= 2
 0 <= py_2_fold <= 2
 0 <= py_2_call <= 2
 0 <= py_2_raise <= 2
Binaries
 x_1_check
 x_1_bet_fold
 x_1_bet_call
 x_2_check
 x_2_bet_fold
 x_2_bet_call
 y_1_fold
 y_1_call
 y_1_raise
 y_2_fold
 y_2_call
 y_2_raise
End
