//
// Created by Swimming on 2026. 12. 27..
//
#include <iostream>
#include <vector>
#include <algorithm>
#include <string>

using namespace std;
int main() {
    int testcase_num;
    cin >> testcase_num;

    int answer = 0;

    for (int i = 0; i < testcase_num; i++) {
        string word;
        cin >> word;

        //단어마다 초기화되도록 for문 안으로 이동
        vector <char> arr;
        char cur_alpha = 0;
        bool is_group = true;

        for (int j = 0; j < word.size(); j++) {
            char alpha = word[j];
            //1. 배열에 없으면 넣어야함.
            if (find(arr.begin(), arr.end(), alpha) == arr.end()) {
                arr.push_back(alpha);
                //현재 대상 알파벳을 현재 알파벳으로 변경
                cur_alpha = alpha; 
                continue;
            }
            //이미 배열에 있는 경우
            else {
                //같은 알파벳이 여러개 나오는 경우
                if (alpha == cur_alpha) {
                    continue;
                }
                //다른경우
                else {
                    is_group = false;
                    break;
                }
            }
        }

        //끝까지 돌면 그룹단어
        if (is_group) {
            answer += 1;
        }
    }
    cout << answer;
}