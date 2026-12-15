#include <iostream>
using namespace std;

int main() {
    int answer_arr[26]; //(-1, -1, ....)
    int num_arr[26]; //(97, 98, ...)
    string word;

    for(int i = 0; i < 26; i++) {
        answer_arr[i] = -1;
    }

    for(int i = 0 ; i < 26; i++) {
        num_arr[i] = i + 97;
    }

    cin >> word; //baekjoon

    for(int i = 0; i < size(word); i++) {
        int cur_char = word[i]; //cur_char == b(98)

        for(int j = 0; j < 26; j++) {
            if(answer_arr[j] == -1 && num_arr[j] == cur_char) {
                answer_arr[j] = i;
                break;
            }
        }
    }

    for(int i = 0; i < size(answer_arr); i++) {
        cout << answer_arr[i] << " ";
    }
}