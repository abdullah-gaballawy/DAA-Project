#include <iostream>
#include <vector>
using namespace std;

struct State
{
    int visited;
    int last;
};

vector<State> getNewStates(
    const State &current,
    const vector<vector<bool>> &friends)
{
    vector<State> newStates;
    int n = friends.size();

    for (int next = 0; next < n; next++)
    {
        if (friends[current.last][next] &&
            ((current.visited >> next) & 1) == 0)
        {

            State newState = current;
            newState.visited = current.visited | (1 << next);
            newState.last = next;

            newStates.push_back(newState);
        }
    }

    return newStates;
}

bool allVisitedCheck(const State &s, int n)
{
    return s.visited == (1 << n) - 1;
}

bool canCompleteCircuit(
    const State &current,
    const vector<vector<bool>> &friends,
    vector<vector<int>> &dp,
    vector<vector<int>> &nextNode)
{
    int n = friends.size();

    if (dp[current.visited][current.last] != -1)
    {
        return dp[current.visited][current.last] == 1;
    }

    if (allVisitedCheck(current, n))
    {
        bool result = friends[current.last][0];

        dp[current.visited][current.last] = result;
        return result;
    }

    for (const State &newState : getNewStates(current, friends))
    {
        if (canCompleteCircuit(newState, friends, dp, nextNode))
        {

            dp[current.visited][current.last] = 1;
            nextNode[current.visited][current.last] = newState.last;

            return true;
        }
    }

    dp[current.visited][current.last] = 0;
    return false;
}

vector<int> HamiltonianCircuit(
    int n,
    const vector<vector<bool>> &friends)
{
    vector<int> path;

    if (n <= 2 || (int)friends.size() != n)
    {
        return path;
    }

    State initial;
    initial.visited = 1;
    initial.last = 0;

    vector<vector<int>> dp(1 << n, vector<int>(n, -1));
    vector<vector<int>> nextNode(1 << n, vector<int>(n, -1));

    if (!canCompleteCircuit(initial, friends, dp, nextNode))
    {
        return path;
    }

    State current = initial;

    while (true)
    {
        path.push_back(current.last);

        if (allVisitedCheck(current, n))
        {
            break;
        }

        int nxt = nextNode[current.visited][current.last];

        current.visited = current.visited | (1 << nxt);
        current.last = nxt;
    }

    return path;
}

vector<int> seatKnights(
    int n,
    const vector<vector<bool>> &friends)
{
    return HamiltonianCircuit(n, friends);
}

int main()
{

    // Test Case 1
    int n1 = 3;

    vector<vector<bool>> friends1 = {
        {0, 1, 1},
        {1, 0, 1},
        {1, 1, 0}};

    // Test Case 2
    int n2 = 4;

    vector<vector<bool>> friends2 = {
        {0, 1, 1, 0},
        {1, 0, 1, 1},
        {1, 1, 0, 1},
        {0, 1, 1, 0}};

    // Test Case 3
    int n3 = 5;

    vector<vector<bool>> friends3 = {
        {0, 1, 1, 1, 1},
        {1, 0, 1, 1, 0},
        {1, 1, 0, 1, 1},
        {1, 1, 1, 0, 1},
        {1, 0, 1, 1, 0}};

    // Run Test Cases
    vector<int> seating;

    cout << "Test Case 1:\n";
    seating = seatKnights(n1, friends1);

    if (seating.empty())
    {
        cout << "No valid seating\n";
    }
    else
    {
        cout << "Valid seating: ";
        for (int x : seating)
            cout << x << " ";
        cout << "\n";
    }

    cout << "\nTest Case 2:\n";
    seating = seatKnights(n2, friends2);

    if (seating.empty())
    {
        cout << "No valid seating\n";
    }
    else
    {
        cout << "Valid seating: ";
        for (int x : seating)
            cout << x << " ";
        cout << "\n";
    }

    cout << "\nTest Case 3:\n";
    seating = seatKnights(n3, friends3);

    if (seating.empty())
    {
        cout << "No valid seating\n";
    }
    else
    {
        cout << "Valid seating: ";
        for (int x : seating)
            cout << x << " ";
        cout << "\n";
    }

    return 0;
}
