#include <iostream>
using namespace std;

int main() {
    int testcase_num;
    cin >> testcase_num;

    for(int i = 0; i < testcase_num; i++) {
        int repeat_num;
        string word;

        cin >> repeat_num >> word;
        for(int j = 0; j < size(word); j++) {
            char cur_word = word[j];
            
            for(int k = 0; k < repeat_num; k++) {
                cout << cur_word;
            }
        }
        cout << "\n";
    }
}