//
// Created by Swimming on 2026. 12. 14..
//
#include <iostream>
using namespace std;
int main() {
    int A, B, C;
    cin >> A >> B >> C;
    int num_A = (A+B)%C;
    int num_B = ((A%C) + (B%C))%C;
    int num_C = (A * B)%C;
    int num_D = ((A%C) * (B%C))%C;

    cout << num_A << "\n";
    cout << num_B << "\n";
    cout << num_C << "\n";
    cout << num_D << "\n";

}
