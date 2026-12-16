//
// Created by Swimming on 2026. 12. 17..
//
#include <iostream>
#include <vector>
using namespace std;

int main() {
    //숫자 리스트
    int num_list[10];

    //나머지 리스트
    vector <int> remain_list;

    //숫자 리스트 채우기
    for (int i = 0; i < 10; i++) {
        cin >> num_list[i];
    }

    for (int i = 0; i < 10; i++) {
        int cal_num = num_list[i] % 42;
        bool found = false;
        for (int j = 0; j < remain_list.size(); j++) {
            //이미 나머지가 기록이 되어있다면
            if (remain_list[j] == cal_num) {
                found = true;
                break;
            }
        }
        //없으면 추가
        if (!found) remain_list.push_back(cal_num);
    }
    int answer = remain_list.size();
    cout << answer;

}