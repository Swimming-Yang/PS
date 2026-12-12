//
// Created by Swimming on 2026. 12. 12..
//

#include <iostream>
using namespace std;

int main() {
    int num;
    cin >> num;
    int cur_num;
    cur_num = num - 1;

    for (int i = 0; i < num; i++) {
        for (int j = 0; j <= cur_num - 1; j++) {
            cout << " ";
        }
        for (int k = 0; k < num - cur_num; k++) {
            cout << "*";
        }
        cur_num -= 1;
        cur_num - 1;
        cout << "\n";
    }
}
