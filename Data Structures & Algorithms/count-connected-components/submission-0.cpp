class Solution {
public:
    int countComponents(int n, vector<vector<int>>& edges) {
        unordered_map<int, vector<int>> adjList;
        for(vector<int> edge : edges){
            adjList[edge[0]].push_back(edge[1]);
            adjList[edge[1]].push_back(edge[0]);
        }

        vector<int> seen(n, -1);
        int count = 0;
        
        for(int i = 0; i < n; i++){
            if(seen[i] == -1){
                queue<int> q;
                q.push(i);
                seen[i] = 1;
                count++;

                while(!q.empty()){
                    int curNode = q.front();
                    q.pop();

                    for(int neighbor : adjList[curNode]){
                        if(seen[neighbor] == -1){
                            q.push(neighbor);
                            seen[neighbor] = 1;
                        }
                    }
                }
            }
        }

        return count;
    }
};
