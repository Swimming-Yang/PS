//
// Created by Swimming on 2026. 12. 14..
//
#include <iostream>
using namespace std;

int main() {
    int arr_num;
    cin >> arr_num;

    int arr[arr_num];

    for (int i = 0; i < arr_num; i++) {
        cin >> arr[i];
    }

    int max_num = arr[0];
    int min_num = arr[0];

    for (int i = 1; i < arr_num; i++) {
        if (arr[i] > max_num) {
            max_num = arr[i];
        }

        if (arr[i] < min_num) {
            min_num = arr[i];
        }
    }

    cout << min_num << " " << max_num;



}

