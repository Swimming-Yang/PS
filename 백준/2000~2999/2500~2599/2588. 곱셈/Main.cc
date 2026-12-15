//
// Created by Swimming on 2026. 12. 14..
//
#include <iostream>
#include <string>
using namespace std;

int main() {
    int num_a;
    int num_b;

    cin >> num_a;
    cin >> num_b;
    int num_3b;
    int num_4b;
    int num_5b;

    int num_3;
    int num_4;
    int num_5;
    int num_6;

    num_3b = num_b / 100; //3
    num_4b = (num_b % 100) / 10; // 8
    num_5b = (num_b % 10);

    num_3 = num_a * num_3b;
    num_4 = num_a * num_4b;
    num_5 = num_a * num_5b;
    num_6 = num_a * num_b;

    cout << num_5 << "\n";
    cout << num_4 << "\n";
    cout << num_3 << "\n";
    cout << num_6 << "\n";





}
