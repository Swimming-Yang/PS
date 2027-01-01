//
// Created by Swimming on 2027. 1. 1..
//

#include <iostream>
using namespace std;

int main() {
    //첫째 줄에 카드의 개수 와 타겟 넘버가 주어진다.
    int card_num, target_num;
    cin >> card_num >> target_num;

    //card_num개의 숫자를 저장할 배열
    int arr[card_num];
    for (int i = 0; i < card_num; i++) {
        cin >> arr[i];
    }

    //최대 숫자를 저장할 변수
    int answer = 0;
    //각 조합의 임시 합을 저장할 변수
    int sum = 0;

    //3중 반복문 완전탐색을 돌려 숫자를 찾으며 반복횟수를 줄이기 위해 target_num과 동일한숫자가 나오면 종료
    for (int i = 0; i < card_num - 2; i++) {
        int first_num = arr[i];
        for (int j = i + 1; j < card_num - 1; j++) {
            int second_num = arr[j];
            for (int k = j + 1; k < card_num; k++) {
                int third_num = arr[k];
                sum = first_num + second_num + third_num;
                //목표 넘버에 조금더 가까울 경우 정답 교체
                if (sum <= target_num && sum > answer) answer = sum;
                if (sum == target_num) break;
            }
            if (sum == target_num) break;
        }
        if (sum == target_num) break;
    }

    cout << answer;
}