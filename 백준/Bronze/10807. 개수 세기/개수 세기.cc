//
// Created by Swimming on 2026. 12. 8..
//
#include <iostream>

using namespace std;

int main() {
    int length;
    //길이 입력
    cin >> length;
    int arr[length];

    for (int i = 0; i < length; i++) {
        cin >> arr[i];
    }

    int target_num;
    cin >> target_num;
    int answer = 0;
    for (int j = 0; j < length; j++) {
        if (arr[j] == target_num) answer += 1;
    }

    cout << answer;
}