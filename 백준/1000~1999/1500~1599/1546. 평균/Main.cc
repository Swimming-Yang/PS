#include <iostream>
#include <vector>
using namespace std;

int main() {
    //과목의 개수 
    int score_num;
    cin >> score_num;
    //최고 점수
    int max_score = 0;

    float answer = 0;

    vector <float> arr;
    //동적배열에 스코어 주입
    for(int i = 0; i < score_num; i++) {
        float cur_num;
        cin >> cur_num;

        arr.push_back(cur_num);
        if(cur_num > max_score) max_score = cur_num;
    }

    //새로운 점수로 변경
    for(int i  = 0; i < score_num; i++) {
        arr[i] = (arr[i] / max_score) * 100;
        answer += arr[i];
    }

    //평균 계산
    answer /= score_num;
    cout << answer;
}