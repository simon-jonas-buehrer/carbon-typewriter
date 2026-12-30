#pragma once
constexpr int NKEYS = 61;
constexpr int K_SHIFT_L = 46;
constexpr int K_SHIFT_R = 57;
constexpr int K_CODE = 45;
constexpr int K_LOCK = 31;
constexpr int K_SPACE = 59;
constexpr int K_RETURN = 44;
constexpr int K_BACKSPACE = 29;
constexpr int K_CORRECTION = 60;
const char *const labels[NKEYS] = {"Margin release", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "'", "^", "Reloc", "Index", "L Mar", "Tab", "q", "w", "e", "r", "t", "z", "u", "i", "o", "p", "ü", "¨", "Backspace", "T+", "Lock", "a", "s", "d", "f", "g", "h", "j", "k", "l", "ö", "ä", "$", "Return", "Code", "Shift L", "y", "x", "c", "v", "b", "n", "m", ",", ".", "-", "Shift R", "Word Out", "Space", "Correction"};
const char *const shifted[NKEYS] = {"Margin release", "+", "\"", "*", "ç", "%", "&", "/", "(", ")", "=", "?", "`", "Reloc", "Index", "L Mar", "Tab", "Q", "W", "E", "R", "T", "Z", "U", "I", "O", "P", "è", "´", "Backspace", "T+", "Lock", "A", "S", "D", "F", "G", "H", "J", "K", "L", "é", "à", "£", "Return", "Code", "Shift L", "Y", "X", "C", "V", "B", "N", "M", ";", ":", "_", "Shift R", "Word Out", "Space", "Correction"};
