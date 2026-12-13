//
// Created by Swimming on 2026. 12. 13..
//
#include <iostream>
using namespace std;

int main() {
    int max_num = 0;
    int max_index = 0;
    for (int i = 1; i <= 9; i++) {
        int cur_num;
        cin >> cur_num;
        if (cur_num > max_num) {
            max_num = cur_num;
            max_index = i;
        }
    }

    cout << max_num << "\n";
    cout << max_index;
}