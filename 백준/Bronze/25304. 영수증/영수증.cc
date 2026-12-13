//
// Created by Swimming on 2026. 12. 13..
//
#include <iostream>
using namespace std;

int main() {
    int total;
    int things;
    cin >> total;
    cin >> things;
    int total_things = 0;

    for (int i = 0; i < things; i++) {
        int a;
        int b;
        cin >> a >> b;
        int cur_total = a * b;
        total_things += cur_total;
    }

    if (total_things == total) {
        cout << "Yes";
    }
    else cout << "No";
}
