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
 one_x_3: + 1 x_3_check + 1 x_3_bet_fold + 1 x_3_bet_call = 1
 one_y_3: + 1 y_3_fold + 1 y_3_call + 1 y_3_raise = 1
 prefix_x_3_0: - 1 x_3_check - 1 px_2_check + 1 px_3_check = 0
 prefix_x_3_1: - 1 x_3_bet_fold - 1 px_2_bet_fold + 1 px_3_bet_fold = 0
 prefix_x_3_2: - 1 x_3_bet_call - 1 px_2_bet_call + 1 px_3_bet_call = 0
 prefix_y_3_0: - 1 y_3_fold - 1 py_2_fold + 1 py_3_fold = 0
 prefix_y_3_1: - 1 y_3_call - 1 py_2_call + 1 py_3_call = 0
 prefix_y_3_2: - 1 y_3_raise - 1 py_2_raise + 1 py_3_raise = 0
 one_x_4: + 1 x_4_check + 1 x_4_bet_fold + 1 x_4_bet_call = 1
 one_y_4: + 1 y_4_fold + 1 y_4_call + 1 y_4_raise = 1
 prefix_x_4_0: - 1 x_4_check - 1 px_3_check + 1 px_4_check = 0
 prefix_x_4_1: - 1 x_4_bet_fold - 1 px_3_bet_fold + 1 px_4_bet_fold = 0
 prefix_x_4_2: - 1 x_4_bet_call - 1 px_3_bet_call + 1 px_4_bet_call = 0
 prefix_y_4_0: - 1 y_4_fold - 1 py_3_fold + 1 py_4_fold = 0
 prefix_y_4_1: - 1 y_4_call - 1 py_3_call + 1 py_4_call = 0
 prefix_y_4_2: - 1 y_4_raise - 1 py_3_raise + 1 py_4_raise = 0
 one_x_5: + 1 x_5_check + 1 x_5_bet_fold + 1 x_5_bet_call = 1
 one_y_5: + 1 y_5_fold + 1 y_5_call + 1 y_5_raise = 1
 prefix_x_5_0: - 1 x_5_check - 1 px_4_check + 1 px_5_check = 0
 prefix_x_5_1: - 1 x_5_bet_fold - 1 px_4_bet_fold + 1 px_5_bet_fold = 0
 prefix_x_5_2: - 1 x_5_bet_call - 1 px_4_bet_call + 1 px_5_bet_call = 0
 prefix_y_5_0: - 1 y_5_fold - 1 py_4_fold + 1 py_5_fold = 0
 prefix_y_5_1: - 1 y_5_call - 1 py_4_call + 1 py_5_call = 0
 prefix_y_5_2: - 1 y_5_raise - 1 py_4_raise + 1 py_5_raise = 0
 one_x_6: + 1 x_6_check + 1 x_6_bet_fold + 1 x_6_bet_call = 1
 one_y_6: + 1 y_6_fold + 1 y_6_call + 1 y_6_raise = 1
 prefix_x_6_0: - 1 x_6_check - 1 px_5_check + 1 px_6_check = 0
 prefix_x_6_1: - 1 x_6_bet_fold - 1 px_5_bet_fold + 1 px_6_bet_fold = 0
 prefix_x_6_2: - 1 x_6_bet_call - 1 px_5_bet_call + 1 px_6_bet_call = 0
 prefix_y_6_0: - 1 y_6_fold - 1 py_5_fold + 1 py_6_fold = 0
 prefix_y_6_1: - 1 y_6_call - 1 py_5_call + 1 py_6_call = 0
 prefix_y_6_2: - 1 y_6_raise - 1 py_5_raise + 1 py_6_raise = 0
 one_x_7: + 1 x_7_check + 1 x_7_bet_fold + 1 x_7_bet_call = 1
 one_y_7: + 1 y_7_fold + 1 y_7_call + 1 y_7_raise = 1
 prefix_x_7_0: - 1 x_7_check - 1 px_6_check + 1 px_7_check = 0
 prefix_x_7_1: - 1 x_7_bet_fold - 1 px_6_bet_fold + 1 px_7_bet_fold = 0
 prefix_x_7_2: - 1 x_7_bet_call - 1 px_6_bet_call + 1 px_7_bet_call = 0
 prefix_y_7_0: - 1 y_7_fold - 1 py_6_fold + 1 py_7_fold = 0
 prefix_y_7_1: - 1 y_7_call - 1 py_6_call + 1 py_7_call = 0
 prefix_y_7_2: - 1 y_7_raise - 1 py_6_raise + 1 py_7_raise = 0
 one_x_8: + 1 x_8_check + 1 x_8_bet_fold + 1 x_8_bet_call = 1
 one_y_8: + 1 y_8_fold + 1 y_8_call + 1 y_8_raise = 1
 prefix_x_8_0: - 1 x_8_check - 1 px_7_check + 1 px_8_check = 0
 prefix_x_8_1: - 1 x_8_bet_fold - 1 px_7_bet_fold + 1 px_8_bet_fold = 0
 prefix_x_8_2: - 1 x_8_bet_call - 1 px_7_bet_call + 1 px_8_bet_call = 0
 prefix_y_8_0: - 1 y_8_fold - 1 py_7_fold + 1 py_8_fold = 0
 prefix_y_8_1: - 1 y_8_call - 1 py_7_call + 1 py_8_call = 0
 prefix_y_8_2: - 1 y_8_raise - 1 py_7_raise + 1 py_8_raise = 0
 one_x_9: + 1 x_9_check + 1 x_9_bet_fold + 1 x_9_bet_call = 1
 one_y_9: + 1 y_9_fold + 1 y_9_call + 1 y_9_raise = 1
 prefix_x_9_0: - 1 x_9_check - 1 px_8_check + 1 px_9_check = 0
 prefix_x_9_1: - 1 x_9_bet_fold - 1 px_8_bet_fold + 1 px_9_bet_fold = 0
 prefix_x_9_2: - 1 x_9_bet_call - 1 px_8_bet_call + 1 px_9_bet_call = 0
 prefix_y_9_0: - 1 y_9_fold - 1 py_8_fold + 1 py_9_fold = 0
 prefix_y_9_1: - 1 y_9_call - 1 py_8_call + 1 py_9_call = 0
 prefix_y_9_2: - 1 y_9_raise - 1 py_8_raise + 1 py_9_raise = 0
 one_x_10: + 1 x_10_check + 1 x_10_bet_fold + 1 x_10_bet_call = 1
 one_y_10: + 1 y_10_fold + 1 y_10_call + 1 y_10_raise = 1
 prefix_x_10_0: - 1 x_10_check - 1 px_9_check + 1 px_10_check = 0
 prefix_x_10_1: - 1 x_10_bet_fold - 1 px_9_bet_fold + 1 px_10_bet_fold = 0
 prefix_x_10_2: - 1 x_10_bet_call - 1 px_9_bet_call + 1 px_10_bet_call = 0
 prefix_y_10_0: - 1 y_10_fold - 1 py_9_fold + 1 py_10_fold = 0
 prefix_y_10_1: - 1 y_10_call - 1 py_9_call + 1 py_10_call = 0
 prefix_y_10_2: - 1 y_10_raise - 1 py_9_raise + 1 py_10_raise = 0
 one_x_11: + 1 x_11_check + 1 x_11_bet_fold + 1 x_11_bet_call = 1
 one_y_11: + 1 y_11_fold + 1 y_11_call + 1 y_11_raise = 1
 prefix_x_11_0: - 1 x_11_check - 1 px_10_check + 1 px_11_check = 0
 prefix_x_11_1: - 1 x_11_bet_fold - 1 px_10_bet_fold + 1 px_11_bet_fold = 0
 prefix_x_11_2: - 1 x_11_bet_call - 1 px_10_bet_call + 1 px_11_bet_call = 0
 prefix_y_11_0: - 1 y_11_fold - 1 py_10_fold + 1 py_11_fold = 0
 prefix_y_11_1: - 1 y_11_call - 1 py_10_call + 1 py_11_call = 0
 prefix_y_11_2: - 1 y_11_raise - 1 py_10_raise + 1 py_11_raise = 0
 one_x_12: + 1 x_12_check + 1 x_12_bet_fold + 1 x_12_bet_call = 1
 one_y_12: + 1 y_12_fold + 1 y_12_call + 1 y_12_raise = 1
 prefix_x_12_0: - 1 x_12_check - 1 px_11_check + 1 px_12_check = 0
 prefix_x_12_1: - 1 x_12_bet_fold - 1 px_11_bet_fold + 1 px_12_bet_fold = 0
 prefix_x_12_2: - 1 x_12_bet_call - 1 px_11_bet_call + 1 px_12_bet_call = 0
 prefix_y_12_0: - 1 y_12_fold - 1 py_11_fold + 1 py_12_fold = 0
 prefix_y_12_1: - 1 y_12_call - 1 py_11_call + 1 py_12_call = 0
 prefix_y_12_2: - 1 y_12_raise - 1 py_11_raise + 1 py_12_raise = 0
 one_x_13: + 1 x_13_check + 1 x_13_bet_fold + 1 x_13_bet_call = 1
 one_y_13: + 1 y_13_fold + 1 y_13_call + 1 y_13_raise = 1
 prefix_x_13_0: - 1 x_13_check - 1 px_12_check + 1 px_13_check = 0
 prefix_x_13_1: - 1 x_13_bet_fold - 1 px_12_bet_fold + 1 px_13_bet_fold = 0
 prefix_x_13_2: - 1 x_13_bet_call - 1 px_12_bet_call + 1 px_13_bet_call = 0
 prefix_y_13_0: - 1 y_13_fold - 1 py_12_fold + 1 py_13_fold = 0
 prefix_y_13_1: - 1 y_13_call - 1 py_12_call + 1 py_13_call = 0
 prefix_y_13_2: - 1 y_13_raise - 1 py_12_raise + 1 py_13_raise = 0
 one_x_14: + 1 x_14_check + 1 x_14_bet_fold + 1 x_14_bet_call = 1
 one_y_14: + 1 y_14_fold + 1 y_14_call + 1 y_14_raise = 1
 prefix_x_14_0: - 1 x_14_check - 1 px_13_check + 1 px_14_check = 0
 prefix_x_14_1: - 1 x_14_bet_fold - 1 px_13_bet_fold + 1 px_14_bet_fold = 0
 prefix_x_14_2: - 1 x_14_bet_call - 1 px_13_bet_call + 1 px_14_bet_call = 0
 prefix_y_14_0: - 1 y_14_fold - 1 py_13_fold + 1 py_14_fold = 0
 prefix_y_14_1: - 1 y_14_call - 1 py_13_call + 1 py_14_call = 0
 prefix_y_14_2: - 1 y_14_raise - 1 py_13_raise + 1 py_14_raise = 0
 one_x_15: + 1 x_15_check + 1 x_15_bet_fold + 1 x_15_bet_call = 1
 one_y_15: + 1 y_15_fold + 1 y_15_call + 1 y_15_raise = 1
 prefix_x_15_0: - 1 x_15_check - 1 px_14_check + 1 px_15_check = 0
 prefix_x_15_1: - 1 x_15_bet_fold - 1 px_14_bet_fold + 1 px_15_bet_fold = 0
 prefix_x_15_2: - 1 x_15_bet_call - 1 px_14_bet_call + 1 px_15_bet_call = 0
 prefix_y_15_0: - 1 y_15_fold - 1 py_14_fold + 1 py_15_fold = 0
 prefix_y_15_1: - 1 y_15_call - 1 py_14_call + 1 py_15_call = 0
 prefix_y_15_2: - 1 y_15_raise - 1 py_14_raise + 1 py_15_raise = 0
 one_x_16: + 1 x_16_check + 1 x_16_bet_fold + 1 x_16_bet_call = 1
 one_y_16: + 1 y_16_fold + 1 y_16_call + 1 y_16_raise = 1
 prefix_x_16_0: - 1 x_16_check - 1 px_15_check + 1 px_16_check = 0
 prefix_x_16_1: - 1 x_16_bet_fold - 1 px_15_bet_fold + 1 px_16_bet_fold = 0
 prefix_x_16_2: - 1 x_16_bet_call - 1 px_15_bet_call + 1 px_16_bet_call = 0
 prefix_y_16_0: - 1 y_16_fold - 1 py_15_fold + 1 py_16_fold = 0
 prefix_y_16_1: - 1 y_16_call - 1 py_15_call + 1 py_16_call = 0
 prefix_y_16_2: - 1 y_16_raise - 1 py_15_raise + 1 py_16_raise = 0
 one_x_17: + 1 x_17_check + 1 x_17_bet_fold + 1 x_17_bet_call = 1
 one_y_17: + 1 y_17_fold + 1 y_17_call + 1 y_17_raise = 1
 prefix_x_17_0: - 1 x_17_check - 1 px_16_check + 1 px_17_check = 0
 prefix_x_17_1: - 1 x_17_bet_fold - 1 px_16_bet_fold + 1 px_17_bet_fold = 0
 prefix_x_17_2: - 1 x_17_bet_call - 1 px_16_bet_call + 1 px_17_bet_call = 0
 prefix_y_17_0: - 1 y_17_fold - 1 py_16_fold + 1 py_17_fold = 0
 prefix_y_17_1: - 1 y_17_call - 1 py_16_call + 1 py_17_call = 0
 prefix_y_17_2: - 1 y_17_raise - 1 py_16_raise + 1 py_17_raise = 0
 one_x_18: + 1 x_18_check + 1 x_18_bet_fold + 1 x_18_bet_call = 1
 one_y_18: + 1 y_18_fold + 1 y_18_call + 1 y_18_raise = 1
 prefix_x_18_0: - 1 x_18_check - 1 px_17_check + 1 px_18_check = 0
 prefix_x_18_1: - 1 x_18_bet_fold - 1 px_17_bet_fold + 1 px_18_bet_fold = 0
 prefix_x_18_2: - 1 x_18_bet_call - 1 px_17_bet_call + 1 px_18_bet_call = 0
 prefix_y_18_0: - 1 y_18_fold - 1 py_17_fold + 1 py_18_fold = 0
 prefix_y_18_1: - 1 y_18_call - 1 py_17_call + 1 py_18_call = 0
 prefix_y_18_2: - 1 y_18_raise - 1 py_17_raise + 1 py_18_raise = 0
 one_x_19: + 1 x_19_check + 1 x_19_bet_fold + 1 x_19_bet_call = 1
 one_y_19: + 1 y_19_fold + 1 y_19_call + 1 y_19_raise = 1
 prefix_x_19_0: - 1 x_19_check - 1 px_18_check + 1 px_19_check = 0
 prefix_x_19_1: - 1 x_19_bet_fold - 1 px_18_bet_fold + 1 px_19_bet_fold = 0
 prefix_x_19_2: - 1 x_19_bet_call - 1 px_18_bet_call + 1 px_19_bet_call = 0
 prefix_y_19_0: - 1 y_19_fold - 1 py_18_fold + 1 py_19_fold = 0
 prefix_y_19_1: - 1 y_19_call - 1 py_18_call + 1 py_19_call = 0
 prefix_y_19_2: - 1 y_19_raise - 1 py_18_raise + 1 py_19_raise = 0
 one_x_20: + 1 x_20_check + 1 x_20_bet_fold + 1 x_20_bet_call = 1
 one_y_20: + 1 y_20_fold + 1 y_20_call + 1 y_20_raise = 1
 prefix_x_20_0: - 1 x_20_check - 1 px_19_check + 1 px_20_check = 0
 prefix_x_20_1: - 1 x_20_bet_fold - 1 px_19_bet_fold + 1 px_20_bet_fold = 0
 prefix_x_20_2: - 1 x_20_bet_call - 1 px_19_bet_call + 1 px_20_bet_call = 0
 prefix_y_20_0: - 1 y_20_fold - 1 py_19_fold + 1 py_20_fold = 0
 prefix_y_20_1: - 1 y_20_call - 1 py_19_call + 1 py_20_call = 0
 prefix_y_20_2: - 1 y_20_raise - 1 py_19_raise + 1 py_20_raise = 0
 one_x_21: + 1 x_21_check + 1 x_21_bet_fold + 1 x_21_bet_call = 1
 one_y_21: + 1 y_21_fold + 1 y_21_call + 1 y_21_raise = 1
 prefix_x_21_0: - 1 x_21_check - 1 px_20_check + 1 px_21_check = 0
 prefix_x_21_1: - 1 x_21_bet_fold - 1 px_20_bet_fold + 1 px_21_bet_fold = 0
 prefix_x_21_2: - 1 x_21_bet_call - 1 px_20_bet_call + 1 px_21_bet_call = 0
 prefix_y_21_0: - 1 y_21_fold - 1 py_20_fold + 1 py_21_fold = 0
 prefix_y_21_1: - 1 y_21_call - 1 py_20_call + 1 py_21_call = 0
 prefix_y_21_2: - 1 y_21_raise - 1 py_20_raise + 1 py_21_raise = 0
 one_x_22: + 1 x_22_check + 1 x_22_bet_fold + 1 x_22_bet_call = 1
 one_y_22: + 1 y_22_fold + 1 y_22_call + 1 y_22_raise = 1
 prefix_x_22_0: - 1 x_22_check - 1 px_21_check + 1 px_22_check = 0
 prefix_x_22_1: - 1 x_22_bet_fold - 1 px_21_bet_fold + 1 px_22_bet_fold = 0
 prefix_x_22_2: - 1 x_22_bet_call - 1 px_21_bet_call + 1 px_22_bet_call = 0
 prefix_y_22_0: - 1 y_22_fold - 1 py_21_fold + 1 py_22_fold = 0
 prefix_y_22_1: - 1 y_22_call - 1 py_21_call + 1 py_22_call = 0
 prefix_y_22_2: - 1 y_22_raise - 1 py_21_raise + 1 py_22_raise = 0
 one_x_23: + 1 x_23_check + 1 x_23_bet_fold + 1 x_23_bet_call = 1
 one_y_23: + 1 y_23_fold + 1 y_23_call + 1 y_23_raise = 1
 prefix_x_23_0: - 1 x_23_check - 1 px_22_check + 1 px_23_check = 0
 prefix_x_23_1: - 1 x_23_bet_fold - 1 px_22_bet_fold + 1 px_23_bet_fold = 0
 prefix_x_23_2: - 1 x_23_bet_call - 1 px_22_bet_call + 1 px_23_bet_call = 0
 prefix_y_23_0: - 1 y_23_fold - 1 py_22_fold + 1 py_23_fold = 0
 prefix_y_23_1: - 1 y_23_call - 1 py_22_call + 1 py_23_call = 0
 prefix_y_23_2: - 1 y_23_raise - 1 py_22_raise + 1 py_23_raise = 0
 one_x_24: + 1 x_24_check + 1 x_24_bet_fold + 1 x_24_bet_call = 1
 one_y_24: + 1 y_24_fold + 1 y_24_call + 1 y_24_raise = 1
 prefix_x_24_0: - 1 x_24_check - 1 px_23_check + 1 px_24_check = 0
 prefix_x_24_1: - 1 x_24_bet_fold - 1 px_23_bet_fold + 1 px_24_bet_fold = 0
 prefix_x_24_2: - 1 x_24_bet_call - 1 px_23_bet_call + 1 px_24_bet_call = 0
 prefix_y_24_0: - 1 y_24_fold - 1 py_23_fold + 1 py_24_fold = 0
 prefix_y_24_1: - 1 y_24_call - 1 py_23_call + 1 py_24_call = 0
 prefix_y_24_2: - 1 y_24_raise - 1 py_23_raise + 1 py_24_raise = 0
 one_x_25: + 1 x_25_check + 1 x_25_bet_fold + 1 x_25_bet_call = 1
 one_y_25: + 1 y_25_fold + 1 y_25_call + 1 y_25_raise = 1
 prefix_x_25_0: - 1 x_25_check - 1 px_24_check + 1 px_25_check = 0
 prefix_x_25_1: - 1 x_25_bet_fold - 1 px_24_bet_fold + 1 px_25_bet_fold = 0
 prefix_x_25_2: - 1 x_25_bet_call - 1 px_24_bet_call + 1 px_25_bet_call = 0
 prefix_y_25_0: - 1 y_25_fold - 1 py_24_fold + 1 py_25_fold = 0
 prefix_y_25_1: - 1 y_25_call - 1 py_24_call + 1 py_25_call = 0
 prefix_y_25_2: - 1 y_25_raise - 1 py_24_raise + 1 py_25_raise = 0
 one_x_26: + 1 x_26_check + 1 x_26_bet_fold + 1 x_26_bet_call = 1
 one_y_26: + 1 y_26_fold + 1 y_26_call + 1 y_26_raise = 1
 prefix_x_26_0: - 1 x_26_check - 1 px_25_check + 1 px_26_check = 0
 prefix_x_26_1: - 1 x_26_bet_fold - 1 px_25_bet_fold + 1 px_26_bet_fold = 0
 prefix_x_26_2: - 1 x_26_bet_call - 1 px_25_bet_call + 1 px_26_bet_call = 0
 prefix_y_26_0: - 1 y_26_fold - 1 py_25_fold + 1 py_26_fold = 0
 prefix_y_26_1: - 1 y_26_call - 1 py_25_call + 1 py_26_call = 0
 prefix_y_26_2: - 1 y_26_raise - 1 py_25_raise + 1 py_26_raise = 0
 one_x_27: + 1 x_27_check + 1 x_27_bet_fold + 1 x_27_bet_call = 1
 one_y_27: + 1 y_27_fold + 1 y_27_call + 1 y_27_raise = 1
 prefix_x_27_0: - 1 x_27_check - 1 px_26_check + 1 px_27_check = 0
 prefix_x_27_1: - 1 x_27_bet_fold - 1 px_26_bet_fold + 1 px_27_bet_fold = 0
 prefix_x_27_2: - 1 x_27_bet_call - 1 px_26_bet_call + 1 px_27_bet_call = 0
 prefix_y_27_0: - 1 y_27_fold - 1 py_26_fold + 1 py_27_fold = 0
 prefix_y_27_1: - 1 y_27_call - 1 py_26_call + 1 py_27_call = 0
 prefix_y_27_2: - 1 y_27_raise - 1 py_26_raise + 1 py_27_raise = 0
 one_x_28: + 1 x_28_check + 1 x_28_bet_fold + 1 x_28_bet_call = 1
 one_y_28: + 1 y_28_fold + 1 y_28_call + 1 y_28_raise = 1
 prefix_x_28_0: - 1 x_28_check - 1 px_27_check + 1 px_28_check = 0
 prefix_x_28_1: - 1 x_28_bet_fold - 1 px_27_bet_fold + 1 px_28_bet_fold = 0
 prefix_x_28_2: - 1 x_28_bet_call - 1 px_27_bet_call + 1 px_28_bet_call = 0
 prefix_y_28_0: - 1 y_28_fold - 1 py_27_fold + 1 py_28_fold = 0
 prefix_y_28_1: - 1 y_28_call - 1 py_27_call + 1 py_28_call = 0
 prefix_y_28_2: - 1 y_28_raise - 1 py_27_raise + 1 py_28_raise = 0
 one_x_29: + 1 x_29_check + 1 x_29_bet_fold + 1 x_29_bet_call = 1
 one_y_29: + 1 y_29_fold + 1 y_29_call + 1 y_29_raise = 1
 prefix_x_29_0: - 1 x_29_check - 1 px_28_check + 1 px_29_check = 0
 prefix_x_29_1: - 1 x_29_bet_fold - 1 px_28_bet_fold + 1 px_29_bet_fold = 0
 prefix_x_29_2: - 1 x_29_bet_call - 1 px_28_bet_call + 1 px_29_bet_call = 0
 prefix_y_29_0: - 1 y_29_fold - 1 py_28_fold + 1 py_29_fold = 0
 prefix_y_29_1: - 1 y_29_call - 1 py_28_call + 1 py_29_call = 0
 prefix_y_29_2: - 1 y_29_raise - 1 py_28_raise + 1 py_29_raise = 0
 one_x_30: + 1 x_30_check + 1 x_30_bet_fold + 1 x_30_bet_call = 1
 one_y_30: + 1 y_30_fold + 1 y_30_call + 1 y_30_raise = 1
 prefix_x_30_0: - 1 x_30_check - 1 px_29_check + 1 px_30_check = 0
 prefix_x_30_1: - 1 x_30_bet_fold - 1 px_29_bet_fold + 1 px_30_bet_fold = 0
 prefix_x_30_2: - 1 x_30_bet_call - 1 px_29_bet_call + 1 px_30_bet_call = 0
 prefix_y_30_0: - 1 y_30_fold - 1 py_29_fold + 1 py_30_fold = 0
 prefix_y_30_1: - 1 y_30_call - 1 py_29_call + 1 py_30_call = 0
 prefix_y_30_2: - 1 y_30_raise - 1 py_29_raise + 1 py_30_raise = 0
 one_x_31: + 1 x_31_check + 1 x_31_bet_fold + 1 x_31_bet_call = 1
 one_y_31: + 1 y_31_fold + 1 y_31_call + 1 y_31_raise = 1
 prefix_x_31_0: - 1 x_31_check - 1 px_30_check + 1 px_31_check = 0
 prefix_x_31_1: - 1 x_31_bet_fold - 1 px_30_bet_fold + 1 px_31_bet_fold = 0
 prefix_x_31_2: - 1 x_31_bet_call - 1 px_30_bet_call + 1 px_31_bet_call = 0
 prefix_y_31_0: - 1 y_31_fold - 1 py_30_fold + 1 py_31_fold = 0
 prefix_y_31_1: - 1 y_31_call - 1 py_30_call + 1 py_31_call = 0
 prefix_y_31_2: - 1 y_31_raise - 1 py_30_raise + 1 py_31_raise = 0
 lower_bound_1_0_hi: + 1 x_1_check + 1 x_1_bet_fold + 1 x_1_bet_call + 1 lower_1
     - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_1_1_hi: + 1 x_1_check + 3 x_1_bet_fold + 3 x_1_bet_call + 1 lower_1
     - 1 px_31_check - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_1_2_hi: + 1 x_1_check - 3 x_1_bet_fold + 9 x_1_bet_call + 1 lower_1
     - 1 px_31_check + 3 px_31_bet_fold - 9 px_31_bet_call <= 0
 lower_bound_2_0_hi: + 1 x_2_check + 1 x_2_bet_fold + 1 x_2_bet_call + 1 lower_2
     + 2 px_1_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_2_1_hi: + 1 x_2_check + 3 x_2_bet_fold + 3 x_2_bet_call + 1 lower_2
     + 2 px_1_check + 6 px_1_bet_fold + 6 px_1_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_2_2_hi: + 1 x_2_check - 3 x_2_bet_fold + 9 x_2_bet_call + 1 lower_2
     + 2 px_1_check + 18 px_1_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_3_0_hi: + 1 x_3_check + 1 x_3_bet_fold + 1 x_3_bet_call + 1 lower_3
     + 2 px_2_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_3_1_hi: + 1 x_3_check + 3 x_3_bet_fold + 3 x_3_bet_call + 1 lower_3
     + 2 px_2_check + 6 px_2_bet_fold + 6 px_2_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_3_2_hi: + 1 x_3_check - 3 x_3_bet_fold + 9 x_3_bet_call + 1 lower_3
     + 2 px_2_check + 18 px_2_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_4_0_hi: + 1 x_4_check + 1 x_4_bet_fold + 1 x_4_bet_call + 1 lower_4
     + 2 px_3_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_4_1_hi: + 1 x_4_check + 3 x_4_bet_fold + 3 x_4_bet_call + 1 lower_4
     + 2 px_3_check + 6 px_3_bet_fold + 6 px_3_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_4_2_hi: + 1 x_4_check - 3 x_4_bet_fold + 9 x_4_bet_call + 1 lower_4
     + 2 px_3_check + 18 px_3_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_5_0_hi: + 1 x_5_check + 1 x_5_bet_fold + 1 x_5_bet_call + 1 lower_5
     + 2 px_4_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_5_1_hi: + 1 x_5_check + 3 x_5_bet_fold + 3 x_5_bet_call + 1 lower_5
     + 2 px_4_check + 6 px_4_bet_fold + 6 px_4_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_5_2_hi: + 1 x_5_check - 3 x_5_bet_fold + 9 x_5_bet_call + 1 lower_5
     + 2 px_4_check + 18 px_4_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_6_0_hi: + 1 x_6_check + 1 x_6_bet_fold + 1 x_6_bet_call + 1 lower_6
     + 2 px_5_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_6_1_hi: + 1 x_6_check + 3 x_6_bet_fold + 3 x_6_bet_call + 1 lower_6
     + 2 px_5_check + 6 px_5_bet_fold + 6 px_5_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_6_2_hi: + 1 x_6_check - 3 x_6_bet_fold + 9 x_6_bet_call + 1 lower_6
     + 2 px_5_check + 18 px_5_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_7_0_hi: + 1 x_7_check + 1 x_7_bet_fold + 1 x_7_bet_call + 1 lower_7
     + 2 px_6_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_7_1_hi: + 1 x_7_check + 3 x_7_bet_fold + 3 x_7_bet_call + 1 lower_7
     + 2 px_6_check + 6 px_6_bet_fold + 6 px_6_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_7_2_hi: + 1 x_7_check - 3 x_7_bet_fold + 9 x_7_bet_call + 1 lower_7
     + 2 px_6_check + 18 px_6_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_8_0_hi: + 1 x_8_check + 1 x_8_bet_fold + 1 x_8_bet_call + 1 lower_8
     + 2 px_7_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_8_1_hi: + 1 x_8_check + 3 x_8_bet_fold + 3 x_8_bet_call + 1 lower_8
     + 2 px_7_check + 6 px_7_bet_fold + 6 px_7_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_8_2_hi: + 1 x_8_check - 3 x_8_bet_fold + 9 x_8_bet_call + 1 lower_8
     + 2 px_7_check + 18 px_7_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_9_0_hi: + 1 x_9_check + 1 x_9_bet_fold + 1 x_9_bet_call + 1 lower_9
     + 2 px_8_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_9_1_hi: + 1 x_9_check + 3 x_9_bet_fold + 3 x_9_bet_call + 1 lower_9
     + 2 px_8_check + 6 px_8_bet_fold + 6 px_8_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_9_2_hi: + 1 x_9_check - 3 x_9_bet_fold + 9 x_9_bet_call + 1 lower_9
     + 2 px_8_check + 18 px_8_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_10_0_hi: + 1 x_10_check + 1 x_10_bet_fold + 1 x_10_bet_call + 1 lower_10
     + 2 px_9_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_10_1_hi: + 1 x_10_check + 3 x_10_bet_fold + 3 x_10_bet_call + 1 lower_10
     + 2 px_9_check + 6 px_9_bet_fold + 6 px_9_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_10_2_hi: + 1 x_10_check - 3 x_10_bet_fold + 9 x_10_bet_call + 1 lower_10
     + 2 px_9_check + 18 px_9_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_11_0_hi: + 1 x_11_check + 1 x_11_bet_fold + 1 x_11_bet_call + 1 lower_11
     + 2 px_10_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_11_1_hi: + 1 x_11_check + 3 x_11_bet_fold + 3 x_11_bet_call + 1 lower_11
     + 2 px_10_check + 6 px_10_bet_fold + 6 px_10_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_11_2_hi: + 1 x_11_check - 3 x_11_bet_fold + 9 x_11_bet_call + 1 lower_11
     + 2 px_10_check + 18 px_10_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_12_0_hi: + 1 x_12_check + 1 x_12_bet_fold + 1 x_12_bet_call + 1 lower_12
     + 2 px_11_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_12_1_hi: + 1 x_12_check + 3 x_12_bet_fold + 3 x_12_bet_call + 1 lower_12
     + 2 px_11_check + 6 px_11_bet_fold + 6 px_11_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_12_2_hi: + 1 x_12_check - 3 x_12_bet_fold + 9 x_12_bet_call + 1 lower_12
     + 2 px_11_check + 18 px_11_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_13_0_hi: + 1 x_13_check + 1 x_13_bet_fold + 1 x_13_bet_call + 1 lower_13
     + 2 px_12_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_13_1_hi: + 1 x_13_check + 3 x_13_bet_fold + 3 x_13_bet_call + 1 lower_13
     + 2 px_12_check + 6 px_12_bet_fold + 6 px_12_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_13_2_hi: + 1 x_13_check - 3 x_13_bet_fold + 9 x_13_bet_call + 1 lower_13
     + 2 px_12_check + 18 px_12_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_14_0_hi: + 1 x_14_check + 1 x_14_bet_fold + 1 x_14_bet_call + 1 lower_14
     + 2 px_13_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_14_1_hi: + 1 x_14_check + 3 x_14_bet_fold + 3 x_14_bet_call + 1 lower_14
     + 2 px_13_check + 6 px_13_bet_fold + 6 px_13_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_14_2_hi: + 1 x_14_check - 3 x_14_bet_fold + 9 x_14_bet_call + 1 lower_14
     + 2 px_13_check + 18 px_13_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_15_0_hi: + 1 x_15_check + 1 x_15_bet_fold + 1 x_15_bet_call + 1 lower_15
     + 2 px_14_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_15_1_hi: + 1 x_15_check + 3 x_15_bet_fold + 3 x_15_bet_call + 1 lower_15
     + 2 px_14_check + 6 px_14_bet_fold + 6 px_14_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_15_2_hi: + 1 x_15_check - 3 x_15_bet_fold + 9 x_15_bet_call + 1 lower_15
     + 2 px_14_check + 18 px_14_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_16_0_hi: + 1 x_16_check + 1 x_16_bet_fold + 1 x_16_bet_call + 1 lower_16
     + 2 px_15_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_16_1_hi: + 1 x_16_check + 3 x_16_bet_fold + 3 x_16_bet_call + 1 lower_16
     + 2 px_15_check + 6 px_15_bet_fold + 6 px_15_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_16_2_hi: + 1 x_16_check - 3 x_16_bet_fold + 9 x_16_bet_call + 1 lower_16
     + 2 px_15_check + 18 px_15_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_17_0_hi: + 1 x_17_check + 1 x_17_bet_fold + 1 x_17_bet_call + 1 lower_17
     + 2 px_16_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_17_1_hi: + 1 x_17_check + 3 x_17_bet_fold + 3 x_17_bet_call + 1 lower_17
     + 2 px_16_check + 6 px_16_bet_fold + 6 px_16_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_17_2_hi: + 1 x_17_check - 3 x_17_bet_fold + 9 x_17_bet_call + 1 lower_17
     + 2 px_16_check + 18 px_16_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_18_0_hi: + 1 x_18_check + 1 x_18_bet_fold + 1 x_18_bet_call + 1 lower_18
     + 2 px_17_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_18_1_hi: + 1 x_18_check + 3 x_18_bet_fold + 3 x_18_bet_call + 1 lower_18
     + 2 px_17_check + 6 px_17_bet_fold + 6 px_17_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_18_2_hi: + 1 x_18_check - 3 x_18_bet_fold + 9 x_18_bet_call + 1 lower_18
     + 2 px_17_check + 18 px_17_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_19_0_hi: + 1 x_19_check + 1 x_19_bet_fold + 1 x_19_bet_call + 1 lower_19
     + 2 px_18_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_19_1_hi: + 1 x_19_check + 3 x_19_bet_fold + 3 x_19_bet_call + 1 lower_19
     + 2 px_18_check + 6 px_18_bet_fold + 6 px_18_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_19_2_hi: + 1 x_19_check - 3 x_19_bet_fold + 9 x_19_bet_call + 1 lower_19
     + 2 px_18_check + 18 px_18_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_20_0_hi: + 1 x_20_check + 1 x_20_bet_fold + 1 x_20_bet_call + 1 lower_20
     + 2 px_19_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_20_1_hi: + 1 x_20_check + 3 x_20_bet_fold + 3 x_20_bet_call + 1 lower_20
     + 2 px_19_check + 6 px_19_bet_fold + 6 px_19_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_20_2_hi: + 1 x_20_check - 3 x_20_bet_fold + 9 x_20_bet_call + 1 lower_20
     + 2 px_19_check + 18 px_19_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_21_0_hi: + 1 x_21_check + 1 x_21_bet_fold + 1 x_21_bet_call + 1 lower_21
     + 2 px_20_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_21_1_hi: + 1 x_21_check + 3 x_21_bet_fold + 3 x_21_bet_call + 1 lower_21
     + 2 px_20_check + 6 px_20_bet_fold + 6 px_20_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_21_2_hi: + 1 x_21_check - 3 x_21_bet_fold + 9 x_21_bet_call + 1 lower_21
     + 2 px_20_check + 18 px_20_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_22_0_hi: + 1 x_22_check + 1 x_22_bet_fold + 1 x_22_bet_call + 1 lower_22
     + 2 px_21_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_22_1_hi: + 1 x_22_check + 3 x_22_bet_fold + 3 x_22_bet_call + 1 lower_22
     + 2 px_21_check + 6 px_21_bet_fold + 6 px_21_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_22_2_hi: + 1 x_22_check - 3 x_22_bet_fold + 9 x_22_bet_call + 1 lower_22
     + 2 px_21_check + 18 px_21_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_23_0_hi: + 1 x_23_check + 1 x_23_bet_fold + 1 x_23_bet_call + 1 lower_23
     + 2 px_22_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_23_1_hi: + 1 x_23_check + 3 x_23_bet_fold + 3 x_23_bet_call + 1 lower_23
     + 2 px_22_check + 6 px_22_bet_fold + 6 px_22_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_23_2_hi: + 1 x_23_check - 3 x_23_bet_fold + 9 x_23_bet_call + 1 lower_23
     + 2 px_22_check + 18 px_22_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_24_0_hi: + 1 x_24_check + 1 x_24_bet_fold + 1 x_24_bet_call + 1 lower_24
     + 2 px_23_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_24_1_hi: + 1 x_24_check + 3 x_24_bet_fold + 3 x_24_bet_call + 1 lower_24
     + 2 px_23_check + 6 px_23_bet_fold + 6 px_23_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_24_2_hi: + 1 x_24_check - 3 x_24_bet_fold + 9 x_24_bet_call + 1 lower_24
     + 2 px_23_check + 18 px_23_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_25_0_hi: + 1 x_25_check + 1 x_25_bet_fold + 1 x_25_bet_call + 1 lower_25
     + 2 px_24_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_25_1_hi: + 1 x_25_check + 3 x_25_bet_fold + 3 x_25_bet_call + 1 lower_25
     + 2 px_24_check + 6 px_24_bet_fold + 6 px_24_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_25_2_hi: + 1 x_25_check - 3 x_25_bet_fold + 9 x_25_bet_call + 1 lower_25
     + 2 px_24_check + 18 px_24_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_26_0_hi: + 1 x_26_check + 1 x_26_bet_fold + 1 x_26_bet_call + 1 lower_26
     + 2 px_25_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_26_1_hi: + 1 x_26_check + 3 x_26_bet_fold + 3 x_26_bet_call + 1 lower_26
     + 2 px_25_check + 6 px_25_bet_fold + 6 px_25_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_26_2_hi: + 1 x_26_check - 3 x_26_bet_fold + 9 x_26_bet_call + 1 lower_26
     + 2 px_25_check + 18 px_25_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_27_0_hi: + 1 x_27_check + 1 x_27_bet_fold + 1 x_27_bet_call + 1 lower_27
     + 2 px_26_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_27_1_hi: + 1 x_27_check + 3 x_27_bet_fold + 3 x_27_bet_call + 1 lower_27
     + 2 px_26_check + 6 px_26_bet_fold + 6 px_26_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_27_2_hi: + 1 x_27_check - 3 x_27_bet_fold + 9 x_27_bet_call + 1 lower_27
     + 2 px_26_check + 18 px_26_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_28_0_hi: + 1 x_28_check + 1 x_28_bet_fold + 1 x_28_bet_call + 1 lower_28
     + 2 px_27_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_28_1_hi: + 1 x_28_check + 3 x_28_bet_fold + 3 x_28_bet_call + 1 lower_28
     + 2 px_27_check + 6 px_27_bet_fold + 6 px_27_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_28_2_hi: + 1 x_28_check - 3 x_28_bet_fold + 9 x_28_bet_call + 1 lower_28
     + 2 px_27_check + 18 px_27_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_29_0_hi: + 1 x_29_check + 1 x_29_bet_fold + 1 x_29_bet_call + 1 lower_29
     + 2 px_28_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_29_1_hi: + 1 x_29_check + 3 x_29_bet_fold + 3 x_29_bet_call + 1 lower_29
     + 2 px_28_check + 6 px_28_bet_fold + 6 px_28_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_29_2_hi: + 1 x_29_check - 3 x_29_bet_fold + 9 x_29_bet_call + 1 lower_29
     + 2 px_28_check + 18 px_28_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_30_0_hi: + 1 x_30_check + 1 x_30_bet_fold + 1 x_30_bet_call + 1 lower_30
     + 2 px_29_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_30_1_hi: + 1 x_30_check + 3 x_30_bet_fold + 3 x_30_bet_call + 1 lower_30
     + 2 px_29_check + 6 px_29_bet_fold + 6 px_29_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_30_2_hi: + 1 x_30_check - 3 x_30_bet_fold + 9 x_30_bet_call + 1 lower_30
     + 2 px_29_check + 18 px_29_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 lower_bound_31_0_hi: + 1 x_31_check + 1 x_31_bet_fold + 1 x_31_bet_call + 1 lower_31
     + 2 px_30_check - 1 px_31_check - 1 px_31_bet_fold - 1 px_31_bet_call <= 0
 lower_bound_31_1_hi: + 1 x_31_check + 3 x_31_bet_fold + 3 x_31_bet_call + 1 lower_31
     + 2 px_30_check + 6 px_30_bet_fold + 6 px_30_bet_call - 1 px_31_check
     - 3 px_31_bet_fold - 3 px_31_bet_call <= 0
 lower_bound_31_2_hi: + 1 x_31_check - 3 x_31_bet_fold + 9 x_31_bet_call + 1 lower_31
     + 2 px_30_check + 18 px_30_bet_call - 1 px_31_check + 3 px_31_bet_fold
     - 9 px_31_bet_call <= 0
 upper_bound_1_0_hi: + 1 y_1_fold + 1 y_1_call + 1 y_1_raise - 1 upper_1
     - 1 py_31_fold - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_1_1_hi: - 1 y_1_fold + 3 y_1_call + 3 y_1_raise - 1 upper_1
     + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_1_2_hi: - 1 y_1_fold + 3 y_1_call + 9 y_1_raise - 1 upper_1
     + 1 py_31_fold - 3 py_31_call - 9 py_31_raise <= 0
 upper_bound_2_0_hi: + 1 y_2_fold + 1 y_2_call + 1 y_2_raise - 1 upper_2
     + 2 py_1_fold + 2 py_1_call + 2 py_1_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_2_1_hi: - 1 y_2_fold + 3 y_2_call + 3 y_2_raise - 1 upper_2
     + 6 py_1_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_2_2_hi: - 1 y_2_fold + 3 y_2_call + 9 y_2_raise - 1 upper_2
     + 6 py_1_call + 18 py_1_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_3_0_hi: + 1 y_3_fold + 1 y_3_call + 1 y_3_raise - 1 upper_3
     + 2 py_2_fold + 2 py_2_call + 2 py_2_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_3_1_hi: - 1 y_3_fold + 3 y_3_call + 3 y_3_raise - 1 upper_3
     + 6 py_2_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_3_2_hi: - 1 y_3_fold + 3 y_3_call + 9 y_3_raise - 1 upper_3
     + 6 py_2_call + 18 py_2_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_4_0_hi: + 1 y_4_fold + 1 y_4_call + 1 y_4_raise - 1 upper_4
     + 2 py_3_fold + 2 py_3_call + 2 py_3_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_4_1_hi: - 1 y_4_fold + 3 y_4_call + 3 y_4_raise - 1 upper_4
     + 6 py_3_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_4_2_hi: - 1 y_4_fold + 3 y_4_call + 9 y_4_raise - 1 upper_4
     + 6 py_3_call + 18 py_3_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_5_0_hi: + 1 y_5_fold + 1 y_5_call + 1 y_5_raise - 1 upper_5
     + 2 py_4_fold + 2 py_4_call + 2 py_4_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_5_1_hi: - 1 y_5_fold + 3 y_5_call + 3 y_5_raise - 1 upper_5
     + 6 py_4_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_5_2_hi: - 1 y_5_fold + 3 y_5_call + 9 y_5_raise - 1 upper_5
     + 6 py_4_call + 18 py_4_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_6_0_hi: + 1 y_6_fold + 1 y_6_call + 1 y_6_raise - 1 upper_6
     + 2 py_5_fold + 2 py_5_call + 2 py_5_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_6_1_hi: - 1 y_6_fold + 3 y_6_call + 3 y_6_raise - 1 upper_6
     + 6 py_5_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_6_2_hi: - 1 y_6_fold + 3 y_6_call + 9 y_6_raise - 1 upper_6
     + 6 py_5_call + 18 py_5_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_7_0_hi: + 1 y_7_fold + 1 y_7_call + 1 y_7_raise - 1 upper_7
     + 2 py_6_fold + 2 py_6_call + 2 py_6_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_7_1_hi: - 1 y_7_fold + 3 y_7_call + 3 y_7_raise - 1 upper_7
     + 6 py_6_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_7_2_hi: - 1 y_7_fold + 3 y_7_call + 9 y_7_raise - 1 upper_7
     + 6 py_6_call + 18 py_6_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_8_0_hi: + 1 y_8_fold + 1 y_8_call + 1 y_8_raise - 1 upper_8
     + 2 py_7_fold + 2 py_7_call + 2 py_7_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_8_1_hi: - 1 y_8_fold + 3 y_8_call + 3 y_8_raise - 1 upper_8
     + 6 py_7_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_8_2_hi: - 1 y_8_fold + 3 y_8_call + 9 y_8_raise - 1 upper_8
     + 6 py_7_call + 18 py_7_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_9_0_hi: + 1 y_9_fold + 1 y_9_call + 1 y_9_raise - 1 upper_9
     + 2 py_8_fold + 2 py_8_call + 2 py_8_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_9_1_hi: - 1 y_9_fold + 3 y_9_call + 3 y_9_raise - 1 upper_9
     + 6 py_8_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_9_2_hi: - 1 y_9_fold + 3 y_9_call + 9 y_9_raise - 1 upper_9
     + 6 py_8_call + 18 py_8_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_10_0_hi: + 1 y_10_fold + 1 y_10_call + 1 y_10_raise - 1 upper_10
     + 2 py_9_fold + 2 py_9_call + 2 py_9_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_10_1_hi: - 1 y_10_fold + 3 y_10_call + 3 y_10_raise - 1 upper_10
     + 6 py_9_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_10_2_hi: - 1 y_10_fold + 3 y_10_call + 9 y_10_raise - 1 upper_10
     + 6 py_9_call + 18 py_9_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_11_0_hi: + 1 y_11_fold + 1 y_11_call + 1 y_11_raise - 1 upper_11
     + 2 py_10_fold + 2 py_10_call + 2 py_10_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_11_1_hi: - 1 y_11_fold + 3 y_11_call + 3 y_11_raise - 1 upper_11
     + 6 py_10_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_11_2_hi: - 1 y_11_fold + 3 y_11_call + 9 y_11_raise - 1 upper_11
     + 6 py_10_call + 18 py_10_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_12_0_hi: + 1 y_12_fold + 1 y_12_call + 1 y_12_raise - 1 upper_12
     + 2 py_11_fold + 2 py_11_call + 2 py_11_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_12_1_hi: - 1 y_12_fold + 3 y_12_call + 3 y_12_raise - 1 upper_12
     + 6 py_11_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_12_2_hi: - 1 y_12_fold + 3 y_12_call + 9 y_12_raise - 1 upper_12
     + 6 py_11_call + 18 py_11_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_13_0_hi: + 1 y_13_fold + 1 y_13_call + 1 y_13_raise - 1 upper_13
     + 2 py_12_fold + 2 py_12_call + 2 py_12_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_13_1_hi: - 1 y_13_fold + 3 y_13_call + 3 y_13_raise - 1 upper_13
     + 6 py_12_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_13_2_hi: - 1 y_13_fold + 3 y_13_call + 9 y_13_raise - 1 upper_13
     + 6 py_12_call + 18 py_12_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_14_0_hi: + 1 y_14_fold + 1 y_14_call + 1 y_14_raise - 1 upper_14
     + 2 py_13_fold + 2 py_13_call + 2 py_13_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_14_1_hi: - 1 y_14_fold + 3 y_14_call + 3 y_14_raise - 1 upper_14
     + 6 py_13_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_14_2_hi: - 1 y_14_fold + 3 y_14_call + 9 y_14_raise - 1 upper_14
     + 6 py_13_call + 18 py_13_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_15_0_hi: + 1 y_15_fold + 1 y_15_call + 1 y_15_raise - 1 upper_15
     + 2 py_14_fold + 2 py_14_call + 2 py_14_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_15_1_hi: - 1 y_15_fold + 3 y_15_call + 3 y_15_raise - 1 upper_15
     + 6 py_14_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_15_2_hi: - 1 y_15_fold + 3 y_15_call + 9 y_15_raise - 1 upper_15
     + 6 py_14_call + 18 py_14_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_16_0_hi: + 1 y_16_fold + 1 y_16_call + 1 y_16_raise - 1 upper_16
     + 2 py_15_fold + 2 py_15_call + 2 py_15_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_16_1_hi: - 1 y_16_fold + 3 y_16_call + 3 y_16_raise - 1 upper_16
     + 6 py_15_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_16_2_hi: - 1 y_16_fold + 3 y_16_call + 9 y_16_raise - 1 upper_16
     + 6 py_15_call + 18 py_15_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_17_0_hi: + 1 y_17_fold + 1 y_17_call + 1 y_17_raise - 1 upper_17
     + 2 py_16_fold + 2 py_16_call + 2 py_16_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_17_1_hi: - 1 y_17_fold + 3 y_17_call + 3 y_17_raise - 1 upper_17
     + 6 py_16_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_17_2_hi: - 1 y_17_fold + 3 y_17_call + 9 y_17_raise - 1 upper_17
     + 6 py_16_call + 18 py_16_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_18_0_hi: + 1 y_18_fold + 1 y_18_call + 1 y_18_raise - 1 upper_18
     + 2 py_17_fold + 2 py_17_call + 2 py_17_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_18_1_hi: - 1 y_18_fold + 3 y_18_call + 3 y_18_raise - 1 upper_18
     + 6 py_17_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_18_2_hi: - 1 y_18_fold + 3 y_18_call + 9 y_18_raise - 1 upper_18
     + 6 py_17_call + 18 py_17_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_19_0_hi: + 1 y_19_fold + 1 y_19_call + 1 y_19_raise - 1 upper_19
     + 2 py_18_fold + 2 py_18_call + 2 py_18_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_19_1_hi: - 1 y_19_fold + 3 y_19_call + 3 y_19_raise - 1 upper_19
     + 6 py_18_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_19_2_hi: - 1 y_19_fold + 3 y_19_call + 9 y_19_raise - 1 upper_19
     + 6 py_18_call + 18 py_18_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_20_0_hi: + 1 y_20_fold + 1 y_20_call + 1 y_20_raise - 1 upper_20
     + 2 py_19_fold + 2 py_19_call + 2 py_19_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_20_1_hi: - 1 y_20_fold + 3 y_20_call + 3 y_20_raise - 1 upper_20
     + 6 py_19_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_20_2_hi: - 1 y_20_fold + 3 y_20_call + 9 y_20_raise - 1 upper_20
     + 6 py_19_call + 18 py_19_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_21_0_hi: + 1 y_21_fold + 1 y_21_call + 1 y_21_raise - 1 upper_21
     + 2 py_20_fold + 2 py_20_call + 2 py_20_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_21_1_hi: - 1 y_21_fold + 3 y_21_call + 3 y_21_raise - 1 upper_21
     + 6 py_20_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_21_2_hi: - 1 y_21_fold + 3 y_21_call + 9 y_21_raise - 1 upper_21
     + 6 py_20_call + 18 py_20_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_22_0_hi: + 1 y_22_fold + 1 y_22_call + 1 y_22_raise - 1 upper_22
     + 2 py_21_fold + 2 py_21_call + 2 py_21_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_22_1_hi: - 1 y_22_fold + 3 y_22_call + 3 y_22_raise - 1 upper_22
     + 6 py_21_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_22_2_hi: - 1 y_22_fold + 3 y_22_call + 9 y_22_raise - 1 upper_22
     + 6 py_21_call + 18 py_21_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_23_0_hi: + 1 y_23_fold + 1 y_23_call + 1 y_23_raise - 1 upper_23
     + 2 py_22_fold + 2 py_22_call + 2 py_22_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_23_1_hi: - 1 y_23_fold + 3 y_23_call + 3 y_23_raise - 1 upper_23
     + 6 py_22_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_23_2_hi: - 1 y_23_fold + 3 y_23_call + 9 y_23_raise - 1 upper_23
     + 6 py_22_call + 18 py_22_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_24_0_hi: + 1 y_24_fold + 1 y_24_call + 1 y_24_raise - 1 upper_24
     + 2 py_23_fold + 2 py_23_call + 2 py_23_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_24_1_hi: - 1 y_24_fold + 3 y_24_call + 3 y_24_raise - 1 upper_24
     + 6 py_23_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_24_2_hi: - 1 y_24_fold + 3 y_24_call + 9 y_24_raise - 1 upper_24
     + 6 py_23_call + 18 py_23_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_25_0_hi: + 1 y_25_fold + 1 y_25_call + 1 y_25_raise - 1 upper_25
     + 2 py_24_fold + 2 py_24_call + 2 py_24_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_25_1_hi: - 1 y_25_fold + 3 y_25_call + 3 y_25_raise - 1 upper_25
     + 6 py_24_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_25_2_hi: - 1 y_25_fold + 3 y_25_call + 9 y_25_raise - 1 upper_25
     + 6 py_24_call + 18 py_24_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_26_0_hi: + 1 y_26_fold + 1 y_26_call + 1 y_26_raise - 1 upper_26
     + 2 py_25_fold + 2 py_25_call + 2 py_25_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_26_1_hi: - 1 y_26_fold + 3 y_26_call + 3 y_26_raise - 1 upper_26
     + 6 py_25_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_26_2_hi: - 1 y_26_fold + 3 y_26_call + 9 y_26_raise - 1 upper_26
     + 6 py_25_call + 18 py_25_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_27_0_hi: + 1 y_27_fold + 1 y_27_call + 1 y_27_raise - 1 upper_27
     + 2 py_26_fold + 2 py_26_call + 2 py_26_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_27_1_hi: - 1 y_27_fold + 3 y_27_call + 3 y_27_raise - 1 upper_27
     + 6 py_26_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_27_2_hi: - 1 y_27_fold + 3 y_27_call + 9 y_27_raise - 1 upper_27
     + 6 py_26_call + 18 py_26_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_28_0_hi: + 1 y_28_fold + 1 y_28_call + 1 y_28_raise - 1 upper_28
     + 2 py_27_fold + 2 py_27_call + 2 py_27_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_28_1_hi: - 1 y_28_fold + 3 y_28_call + 3 y_28_raise - 1 upper_28
     + 6 py_27_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_28_2_hi: - 1 y_28_fold + 3 y_28_call + 9 y_28_raise - 1 upper_28
     + 6 py_27_call + 18 py_27_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_29_0_hi: + 1 y_29_fold + 1 y_29_call + 1 y_29_raise - 1 upper_29
     + 2 py_28_fold + 2 py_28_call + 2 py_28_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_29_1_hi: - 1 y_29_fold + 3 y_29_call + 3 y_29_raise - 1 upper_29
     + 6 py_28_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_29_2_hi: - 1 y_29_fold + 3 y_29_call + 9 y_29_raise - 1 upper_29
     + 6 py_28_call + 18 py_28_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_30_0_hi: + 1 y_30_fold + 1 y_30_call + 1 y_30_raise - 1 upper_30
     + 2 py_29_fold + 2 py_29_call + 2 py_29_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_30_1_hi: - 1 y_30_fold + 3 y_30_call + 3 y_30_raise - 1 upper_30
     + 6 py_29_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_30_2_hi: - 1 y_30_fold + 3 y_30_call + 9 y_30_raise - 1 upper_30
     + 6 py_29_call + 18 py_29_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 upper_bound_31_0_hi: + 1 y_31_fold + 1 y_31_call + 1 y_31_raise - 1 upper_31
     + 2 py_30_fold + 2 py_30_call + 2 py_30_raise - 1 py_31_fold
     - 1 py_31_call - 1 py_31_raise <= 0
 upper_bound_31_1_hi: - 1 y_31_fold + 3 y_31_call + 3 y_31_raise - 1 upper_31
     + 6 py_30_call + 1 py_31_fold - 3 py_31_call - 3 py_31_raise <= 0
 upper_bound_31_2_hi: - 1 y_31_fold + 3 y_31_call + 9 y_31_raise - 1 upper_31
     + 6 py_30_call + 18 py_30_raise + 1 py_31_fold - 3 py_31_call
     - 9 py_31_raise <= 0
 zero_duality_gap_hi: - 1 lower_1 - 1 lower_2 - 1 lower_3 - 1 lower_4
     - 1 lower_5 - 1 lower_6 - 1 lower_7 - 1 lower_8
     - 1 lower_9 - 1 lower_10 - 1 lower_11 - 1 lower_12
     - 1 lower_13 - 1 lower_14 - 1 lower_15 - 1 lower_16
     - 1 lower_17 - 1 lower_18 - 1 lower_19 - 1 lower_20
     - 1 lower_21 - 1 lower_22 - 1 lower_23 - 1 lower_24
     - 1 lower_25 - 1 lower_26 - 1 lower_27 - 1 lower_28
     - 1 lower_29 - 1 lower_30 - 1 lower_31 + 1 upper_1
     + 1 upper_2 + 1 upper_3 + 1 upper_4 + 1 upper_5
     + 1 upper_6 + 1 upper_7 + 1 upper_8 + 1 upper_9
     + 1 upper_10 + 1 upper_11 + 1 upper_12 + 1 upper_13
     + 1 upper_14 + 1 upper_15 + 1 upper_16 + 1 upper_17
     + 1 upper_18 + 1 upper_19 + 1 upper_20 + 1 upper_21
     + 1 upper_22 + 1 upper_23 + 1 upper_24 + 1 upper_25
     + 1 upper_26 + 1 upper_27 + 1 upper_28 + 1 upper_29
     + 1 upper_30 + 1 upper_31 <= 0
Bounds
 0 <= x_1_check <= 1
 0 <= x_1_bet_fold <= 1
 0 <= x_1_bet_call <= 1
 0 <= x_2_check <= 1
 0 <= x_2_bet_fold <= 1
 0 <= x_2_bet_call <= 1
 0 <= x_3_check <= 1
 0 <= x_3_bet_fold <= 1
 0 <= x_3_bet_call <= 1
 0 <= x_4_check <= 1
 0 <= x_4_bet_fold <= 1
 0 <= x_4_bet_call <= 1
 0 <= x_5_check <= 1
 0 <= x_5_bet_fold <= 1
 0 <= x_5_bet_call <= 1
 0 <= x_6_check <= 1
 0 <= x_6_bet_fold <= 1
 0 <= x_6_bet_call <= 1
 0 <= x_7_check <= 1
 0 <= x_7_bet_fold <= 1
 0 <= x_7_bet_call <= 1
 0 <= x_8_check <= 1
 0 <= x_8_bet_fold <= 1
 0 <= x_8_bet_call <= 1
 0 <= x_9_check <= 1
 0 <= x_9_bet_fold <= 1
 0 <= x_9_bet_call <= 1
 0 <= x_10_check <= 1
 0 <= x_10_bet_fold <= 1
 0 <= x_10_bet_call <= 1
 0 <= x_11_check <= 1
 0 <= x_11_bet_fold <= 1
 0 <= x_11_bet_call <= 1
 0 <= x_12_check <= 1
 0 <= x_12_bet_fold <= 1
 0 <= x_12_bet_call <= 1
 0 <= x_13_check <= 1
 0 <= x_13_bet_fold <= 1
 0 <= x_13_bet_call <= 1
 0 <= x_14_check <= 1
 0 <= x_14_bet_fold <= 1
 0 <= x_14_bet_call <= 1
 0 <= x_15_check <= 1
 0 <= x_15_bet_fold <= 1
 0 <= x_15_bet_call <= 1
 0 <= x_16_check <= 1
 0 <= x_16_bet_fold <= 1
 0 <= x_16_bet_call <= 1
 0 <= x_17_check <= 1
 0 <= x_17_bet_fold <= 1
 0 <= x_17_bet_call <= 1
 0 <= x_18_check <= 1
 0 <= x_18_bet_fold <= 1
 0 <= x_18_bet_call <= 1
 0 <= x_19_check <= 1
 0 <= x_19_bet_fold <= 1
 0 <= x_19_bet_call <= 1
 0 <= x_20_check <= 1
 0 <= x_20_bet_fold <= 1
 0 <= x_20_bet_call <= 1
 0 <= x_21_check <= 1
 0 <= x_21_bet_fold <= 1
 0 <= x_21_bet_call <= 1
 0 <= x_22_check <= 1
 0 <= x_22_bet_fold <= 1
 0 <= x_22_bet_call <= 1
 0 <= x_23_check <= 1
 0 <= x_23_bet_fold <= 1
 0 <= x_23_bet_call <= 1
 0 <= x_24_check <= 1
 0 <= x_24_bet_fold <= 1
 0 <= x_24_bet_call <= 1
 0 <= x_25_check <= 1
 0 <= x_25_bet_fold <= 1
 0 <= x_25_bet_call <= 1
 0 <= x_26_check <= 1
 0 <= x_26_bet_fold <= 1
 0 <= x_26_bet_call <= 1
 0 <= x_27_check <= 1
 0 <= x_27_bet_fold <= 1
 0 <= x_27_bet_call <= 1
 0 <= x_28_check <= 1
 0 <= x_28_bet_fold <= 1
 0 <= x_28_bet_call <= 1
 0 <= x_29_check <= 1
 0 <= x_29_bet_fold <= 1
 0 <= x_29_bet_call <= 1
 0 <= x_30_check <= 1
 0 <= x_30_bet_fold <= 1
 0 <= x_30_bet_call <= 1
 0 <= x_31_check <= 1
 0 <= x_31_bet_fold <= 1
 0 <= x_31_bet_call <= 1
 0 <= y_1_fold <= 1
 0 <= y_1_call <= 1
 0 <= y_1_raise <= 1
 0 <= y_2_fold <= 1
 0 <= y_2_call <= 1
 0 <= y_2_raise <= 1
 0 <= y_3_fold <= 1
 0 <= y_3_call <= 1
 0 <= y_3_raise <= 1
 0 <= y_4_fold <= 1
 0 <= y_4_call <= 1
 0 <= y_4_raise <= 1
 0 <= y_5_fold <= 1
 0 <= y_5_call <= 1
 0 <= y_5_raise <= 1
 0 <= y_6_fold <= 1
 0 <= y_6_call <= 1
 0 <= y_6_raise <= 1
 0 <= y_7_fold <= 1
 0 <= y_7_call <= 1
 0 <= y_7_raise <= 1
 0 <= y_8_fold <= 1
 0 <= y_8_call <= 1
 0 <= y_8_raise <= 1
 0 <= y_9_fold <= 1
 0 <= y_9_call <= 1
 0 <= y_9_raise <= 1
 0 <= y_10_fold <= 1
 0 <= y_10_call <= 1
 0 <= y_10_raise <= 1
 0 <= y_11_fold <= 1
 0 <= y_11_call <= 1
 0 <= y_11_raise <= 1
 0 <= y_12_fold <= 1
 0 <= y_12_call <= 1
 0 <= y_12_raise <= 1
 0 <= y_13_fold <= 1
 0 <= y_13_call <= 1
 0 <= y_13_raise <= 1
 0 <= y_14_fold <= 1
 0 <= y_14_call <= 1
 0 <= y_14_raise <= 1
 0 <= y_15_fold <= 1
 0 <= y_15_call <= 1
 0 <= y_15_raise <= 1
 0 <= y_16_fold <= 1
 0 <= y_16_call <= 1
 0 <= y_16_raise <= 1
 0 <= y_17_fold <= 1
 0 <= y_17_call <= 1
 0 <= y_17_raise <= 1
 0 <= y_18_fold <= 1
 0 <= y_18_call <= 1
 0 <= y_18_raise <= 1
 0 <= y_19_fold <= 1
 0 <= y_19_call <= 1
 0 <= y_19_raise <= 1
 0 <= y_20_fold <= 1
 0 <= y_20_call <= 1
 0 <= y_20_raise <= 1
 0 <= y_21_fold <= 1
 0 <= y_21_call <= 1
 0 <= y_21_raise <= 1
 0 <= y_22_fold <= 1
 0 <= y_22_call <= 1
 0 <= y_22_raise <= 1
 0 <= y_23_fold <= 1
 0 <= y_23_call <= 1
 0 <= y_23_raise <= 1
 0 <= y_24_fold <= 1
 0 <= y_24_call <= 1
 0 <= y_24_raise <= 1
 0 <= y_25_fold <= 1
 0 <= y_25_call <= 1
 0 <= y_25_raise <= 1
 0 <= y_26_fold <= 1
 0 <= y_26_call <= 1
 0 <= y_26_raise <= 1
 0 <= y_27_fold <= 1
 0 <= y_27_call <= 1
 0 <= y_27_raise <= 1
 0 <= y_28_fold <= 1
 0 <= y_28_call <= 1
 0 <= y_28_raise <= 1
 0 <= y_29_fold <= 1
 0 <= y_29_call <= 1
 0 <= y_29_raise <= 1
 0 <= y_30_fold <= 1
 0 <= y_30_call <= 1
 0 <= y_30_raise <= 1
 0 <= y_31_fold <= 1
 0 <= y_31_call <= 1
 0 <= y_31_raise <= 1
 -270 <= lower_1 <= 270
 -270 <= lower_2 <= 270
 -270 <= lower_3 <= 270
 -270 <= lower_4 <= 270
 -270 <= lower_5 <= 270
 -270 <= lower_6 <= 270
 -270 <= lower_7 <= 270
 -270 <= lower_8 <= 270
 -270 <= lower_9 <= 270
 -270 <= lower_10 <= 270
 -270 <= lower_11 <= 270
 -270 <= lower_12 <= 270
 -270 <= lower_13 <= 270
 -270 <= lower_14 <= 270
 -270 <= lower_15 <= 270
 -270 <= lower_16 <= 270
 -270 <= lower_17 <= 270
 -270 <= lower_18 <= 270
 -270 <= lower_19 <= 270
 -270 <= lower_20 <= 270
 -270 <= lower_21 <= 270
 -270 <= lower_22 <= 270
 -270 <= lower_23 <= 270
 -270 <= lower_24 <= 270
 -270 <= lower_25 <= 270
 -270 <= lower_26 <= 270
 -270 <= lower_27 <= 270
 -270 <= lower_28 <= 270
 -270 <= lower_29 <= 270
 -270 <= lower_30 <= 270
 -270 <= lower_31 <= 270
 -270 <= upper_1 <= 270
 -270 <= upper_2 <= 270
 -270 <= upper_3 <= 270
 -270 <= upper_4 <= 270
 -270 <= upper_5 <= 270
 -270 <= upper_6 <= 270
 -270 <= upper_7 <= 270
 -270 <= upper_8 <= 270
 -270 <= upper_9 <= 270
 -270 <= upper_10 <= 270
 -270 <= upper_11 <= 270
 -270 <= upper_12 <= 270
 -270 <= upper_13 <= 270
 -270 <= upper_14 <= 270
 -270 <= upper_15 <= 270
 -270 <= upper_16 <= 270
 -270 <= upper_17 <= 270
 -270 <= upper_18 <= 270
 -270 <= upper_19 <= 270
 -270 <= upper_20 <= 270
 -270 <= upper_21 <= 270
 -270 <= upper_22 <= 270
 -270 <= upper_23 <= 270
 -270 <= upper_24 <= 270
 -270 <= upper_25 <= 270
 -270 <= upper_26 <= 270
 -270 <= upper_27 <= 270
 -270 <= upper_28 <= 270
 -270 <= upper_29 <= 270
 -270 <= upper_30 <= 270
 -270 <= upper_31 <= 270
 0 <= px_1_check <= 31
 0 <= px_1_bet_fold <= 31
 0 <= px_1_bet_call <= 31
 0 <= px_2_check <= 31
 0 <= px_2_bet_fold <= 31
 0 <= px_2_bet_call <= 31
 0 <= px_3_check <= 31
 0 <= px_3_bet_fold <= 31
 0 <= px_3_bet_call <= 31
 0 <= px_4_check <= 31
 0 <= px_4_bet_fold <= 31
 0 <= px_4_bet_call <= 31
 0 <= px_5_check <= 31
 0 <= px_5_bet_fold <= 31
 0 <= px_5_bet_call <= 31
 0 <= px_6_check <= 31
 0 <= px_6_bet_fold <= 31
 0 <= px_6_bet_call <= 31
 0 <= px_7_check <= 31
 0 <= px_7_bet_fold <= 31
 0 <= px_7_bet_call <= 31
 0 <= px_8_check <= 31
 0 <= px_8_bet_fold <= 31
 0 <= px_8_bet_call <= 31
 0 <= px_9_check <= 31
 0 <= px_9_bet_fold <= 31
 0 <= px_9_bet_call <= 31
 0 <= px_10_check <= 31
 0 <= px_10_bet_fold <= 31
 0 <= px_10_bet_call <= 31
 0 <= px_11_check <= 31
 0 <= px_11_bet_fold <= 31
 0 <= px_11_bet_call <= 31
 0 <= px_12_check <= 31
 0 <= px_12_bet_fold <= 31
 0 <= px_12_bet_call <= 31
 0 <= px_13_check <= 31
 0 <= px_13_bet_fold <= 31
 0 <= px_13_bet_call <= 31
 0 <= px_14_check <= 31
 0 <= px_14_bet_fold <= 31
 0 <= px_14_bet_call <= 31
 0 <= px_15_check <= 31
 0 <= px_15_bet_fold <= 31
 0 <= px_15_bet_call <= 31
 0 <= px_16_check <= 31
 0 <= px_16_bet_fold <= 31
 0 <= px_16_bet_call <= 31
 0 <= px_17_check <= 31
 0 <= px_17_bet_fold <= 31
 0 <= px_17_bet_call <= 31
 0 <= px_18_check <= 31
 0 <= px_18_bet_fold <= 31
 0 <= px_18_bet_call <= 31
 0 <= px_19_check <= 31
 0 <= px_19_bet_fold <= 31
 0 <= px_19_bet_call <= 31
 0 <= px_20_check <= 31
 0 <= px_20_bet_fold <= 31
 0 <= px_20_bet_call <= 31
 0 <= px_21_check <= 31
 0 <= px_21_bet_fold <= 31
 0 <= px_21_bet_call <= 31
 0 <= px_22_check <= 31
 0 <= px_22_bet_fold <= 31
 0 <= px_22_bet_call <= 31
 0 <= px_23_check <= 31
 0 <= px_23_bet_fold <= 31
 0 <= px_23_bet_call <= 31
 0 <= px_24_check <= 31
 0 <= px_24_bet_fold <= 31
 0 <= px_24_bet_call <= 31
 0 <= px_25_check <= 31
 0 <= px_25_bet_fold <= 31
 0 <= px_25_bet_call <= 31
 0 <= px_26_check <= 31
 0 <= px_26_bet_fold <= 31
 0 <= px_26_bet_call <= 31
 0 <= px_27_check <= 31
 0 <= px_27_bet_fold <= 31
 0 <= px_27_bet_call <= 31
 0 <= px_28_check <= 31
 0 <= px_28_bet_fold <= 31
 0 <= px_28_bet_call <= 31
 0 <= px_29_check <= 31
 0 <= px_29_bet_fold <= 31
 0 <= px_29_bet_call <= 31
 0 <= px_30_check <= 31
 0 <= px_30_bet_fold <= 31
 0 <= px_30_bet_call <= 31
 0 <= px_31_check <= 31
 0 <= px_31_bet_fold <= 31
 0 <= px_31_bet_call <= 31
 0 <= py_1_fold <= 31
 0 <= py_1_call <= 31
 0 <= py_1_raise <= 31
 0 <= py_2_fold <= 31
 0 <= py_2_call <= 31
 0 <= py_2_raise <= 31
 0 <= py_3_fold <= 31
 0 <= py_3_call <= 31
 0 <= py_3_raise <= 31
 0 <= py_4_fold <= 31
 0 <= py_4_call <= 31
 0 <= py_4_raise <= 31
 0 <= py_5_fold <= 31
 0 <= py_5_call <= 31
 0 <= py_5_raise <= 31
 0 <= py_6_fold <= 31
 0 <= py_6_call <= 31
 0 <= py_6_raise <= 31
 0 <= py_7_fold <= 31
 0 <= py_7_call <= 31
 0 <= py_7_raise <= 31
 0 <= py_8_fold <= 31
 0 <= py_8_call <= 31
 0 <= py_8_raise <= 31
 0 <= py_9_fold <= 31
 0 <= py_9_call <= 31
 0 <= py_9_raise <= 31
 0 <= py_10_fold <= 31
 0 <= py_10_call <= 31
 0 <= py_10_raise <= 31
 0 <= py_11_fold <= 31
 0 <= py_11_call <= 31
 0 <= py_11_raise <= 31
 0 <= py_12_fold <= 31
 0 <= py_12_call <= 31
 0 <= py_12_raise <= 31
 0 <= py_13_fold <= 31
 0 <= py_13_call <= 31
 0 <= py_13_raise <= 31
 0 <= py_14_fold <= 31
 0 <= py_14_call <= 31
 0 <= py_14_raise <= 31
 0 <= py_15_fold <= 31
 0 <= py_15_call <= 31
 0 <= py_15_raise <= 31
 0 <= py_16_fold <= 31
 0 <= py_16_call <= 31
 0 <= py_16_raise <= 31
 0 <= py_17_fold <= 31
 0 <= py_17_call <= 31
 0 <= py_17_raise <= 31
 0 <= py_18_fold <= 31
 0 <= py_18_call <= 31
 0 <= py_18_raise <= 31
 0 <= py_19_fold <= 31
 0 <= py_19_call <= 31
 0 <= py_19_raise <= 31
 0 <= py_20_fold <= 31
 0 <= py_20_call <= 31
 0 <= py_20_raise <= 31
 0 <= py_21_fold <= 31
 0 <= py_21_call <= 31
 0 <= py_21_raise <= 31
 0 <= py_22_fold <= 31
 0 <= py_22_call <= 31
 0 <= py_22_raise <= 31
 0 <= py_23_fold <= 31
 0 <= py_23_call <= 31
 0 <= py_23_raise <= 31
 0 <= py_24_fold <= 31
 0 <= py_24_call <= 31
 0 <= py_24_raise <= 31
 0 <= py_25_fold <= 31
 0 <= py_25_call <= 31
 0 <= py_25_raise <= 31
 0 <= py_26_fold <= 31
 0 <= py_26_call <= 31
 0 <= py_26_raise <= 31
 0 <= py_27_fold <= 31
 0 <= py_27_call <= 31
 0 <= py_27_raise <= 31
 0 <= py_28_fold <= 31
 0 <= py_28_call <= 31
 0 <= py_28_raise <= 31
 0 <= py_29_fold <= 31
 0 <= py_29_call <= 31
 0 <= py_29_raise <= 31
 0 <= py_30_fold <= 31
 0 <= py_30_call <= 31
 0 <= py_30_raise <= 31
 0 <= py_31_fold <= 31
 0 <= py_31_call <= 31
 0 <= py_31_raise <= 31
Binaries
 x_1_check
 x_1_bet_fold
 x_1_bet_call
 x_2_check
 x_2_bet_fold
 x_2_bet_call
 x_3_check
 x_3_bet_fold
 x_3_bet_call
 x_4_check
 x_4_bet_fold
 x_4_bet_call
 x_5_check
 x_5_bet_fold
 x_5_bet_call
 x_6_check
 x_6_bet_fold
 x_6_bet_call
 x_7_check
 x_7_bet_fold
 x_7_bet_call
 x_8_check
 x_8_bet_fold
 x_8_bet_call
 x_9_check
 x_9_bet_fold
 x_9_bet_call
 x_10_check
 x_10_bet_fold
 x_10_bet_call
 x_11_check
 x_11_bet_fold
 x_11_bet_call
 x_12_check
 x_12_bet_fold
 x_12_bet_call
 x_13_check
 x_13_bet_fold
 x_13_bet_call
 x_14_check
 x_14_bet_fold
 x_14_bet_call
 x_15_check
 x_15_bet_fold
 x_15_bet_call
 x_16_check
 x_16_bet_fold
 x_16_bet_call
 x_17_check
 x_17_bet_fold
 x_17_bet_call
 x_18_check
 x_18_bet_fold
 x_18_bet_call
 x_19_check
 x_19_bet_fold
 x_19_bet_call
 x_20_check
 x_20_bet_fold
 x_20_bet_call
 x_21_check
 x_21_bet_fold
 x_21_bet_call
 x_22_check
 x_22_bet_fold
 x_22_bet_call
 x_23_check
 x_23_bet_fold
 x_23_bet_call
 x_24_check
 x_24_bet_fold
 x_24_bet_call
 x_25_check
 x_25_bet_fold
 x_25_bet_call
 x_26_check
 x_26_bet_fold
 x_26_bet_call
 x_27_check
 x_27_bet_fold
 x_27_bet_call
 x_28_check
 x_28_bet_fold
 x_28_bet_call
 x_29_check
 x_29_bet_fold
 x_29_bet_call
 x_30_check
 x_30_bet_fold
 x_30_bet_call
 x_31_check
 x_31_bet_fold
 x_31_bet_call
 y_1_fold
 y_1_call
 y_1_raise
 y_2_fold
 y_2_call
 y_2_raise
 y_3_fold
 y_3_call
 y_3_raise
 y_4_fold
 y_4_call
 y_4_raise
 y_5_fold
 y_5_call
 y_5_raise
 y_6_fold
 y_6_call
 y_6_raise
 y_7_fold
 y_7_call
 y_7_raise
 y_8_fold
 y_8_call
 y_8_raise
 y_9_fold
 y_9_call
 y_9_raise
 y_10_fold
 y_10_call
 y_10_raise
 y_11_fold
 y_11_call
 y_11_raise
 y_12_fold
 y_12_call
 y_12_raise
 y_13_fold
 y_13_call
 y_13_raise
 y_14_fold
 y_14_call
 y_14_raise
 y_15_fold
 y_15_call
 y_15_raise
 y_16_fold
 y_16_call
 y_16_raise
 y_17_fold
 y_17_call
 y_17_raise
 y_18_fold
 y_18_call
 y_18_raise
 y_19_fold
 y_19_call
 y_19_raise
 y_20_fold
 y_20_call
 y_20_raise
 y_21_fold
 y_21_call
 y_21_raise
 y_22_fold
 y_22_call
 y_22_raise
 y_23_fold
 y_23_call
 y_23_raise
 y_24_fold
 y_24_call
 y_24_raise
 y_25_fold
 y_25_call
 y_25_raise
 y_26_fold
 y_26_call
 y_26_raise
 y_27_fold
 y_27_call
 y_27_raise
 y_28_fold
 y_28_call
 y_28_raise
 y_29_fold
 y_29_call
 y_29_raise
 y_30_fold
 y_30_call
 y_30_raise
 y_31_fold
 y_31_call
 y_31_raise
End
