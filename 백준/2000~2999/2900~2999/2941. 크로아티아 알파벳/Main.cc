#include <iostream>
using namespace std;

int main() {
    int answer = 0;
    string word;

    cin >> word;

    for(int i = 0 ; i < word.size(); i++) {
        answer += 1;
        char alpha = word[i];
        if(alpha == 'c') {
            if(word[i + 1] == '-' || word[i + 1] == '=') {
                i += 1;
            }
        }

        else if(alpha == 'd') {
            if(word[i + 1] == 'z') {
                if(word[i + 2] == '=') {
                    i += 2;
                }
            }

            else if(word[i + 1] == '-') {
                i += 1;
            }
        }

        else if(alpha == 'l') {
            if(word[i + 1] == 'j') {
                i += 1;
            }
        }

        else if(alpha == 'n') {
            if(word[i + 1] == 'j') {
                i += 1;
            }
        }

        else if(alpha == 's') {
            if(word[i + 1] == '=') {
                i += 1;
            }
        }

        else if(alpha == 'z') {
            if(word[i + 1] == '=') {
                i += 1;
            }
        }

 
    }
    
    cout << answer;
}