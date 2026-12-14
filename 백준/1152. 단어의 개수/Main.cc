#include <iostream>
#include <string>
using namespace std;

#include <iostream>
#include <string>
using namespace std;

int main() {
    string sentence;
    char cur_word;
    int answer = 0;

    getline(cin, sentence);

    for(int i = 0; i < sentence.size(); i++) {
        cur_word = sentence[i];

        if(cur_word != ' ') {
            if(i == 0 || sentence[i - 1] == ' ') {
                answer += 1;
            }
        }
    }

    cout << answer;
}