#include <iostream>
using namespace std;

int main() {
    int testcase_num;
    cin >> testcase_num;

    for(int i = 0; i < testcase_num; i++) {
        string word;
        int answer = 0;
        int cur_score = 1;

        cin >> word;
        for(int j = 0; j < size(word); j++) {
            char cur_alpha = word[j];
            if(cur_alpha == 'O') {
                answer += cur_score;
                cur_score += 1;
            }

            else if(cur_alpha == 'X') {
                cur_score = 1;
            }
        }
            cout << answer << "\n";
    }
}