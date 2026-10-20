class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        
        int maxArea = 0;
        vector<vector<int>> seen(grid.size(), vector<int>(grid[0].size(), -1));

        for(int i = 0; i < grid.size(); i++){
            for(int k = 0; k < grid[i].size(); k++){
                if(grid[i][k] == 1 && seen[i][k] == -1){
                    int area = 0;
                    queue<pair<int, int>> q;
                    q.push({i, k});
                    seen[i][k] = 1;

                    while(!q.empty()){
                        auto [r, c] = q.front();
                        q.pop();
                        area++;

                        if(r - 1 >= 0 && seen[r-1][c] == -1 && grid[r-1][c] == 1){
                            q.push({r-1, c});
                            seen[r-1][c] = 1;
                        }
                        if(r + 1 < grid.size() && seen[r+1][c] == -1 && grid[r+1][c] == 1){
                            q.push({r+1, c});
                            seen[r+1][c] = 1;
                        }
                        if(c - 1 >= 0 && seen[r][c - 1] == -1 && grid[r][c-1] == 1){
                            q.push({r, c - 1});
                            seen[r][c - 1] = 1;
                        }
                        if(c + 1 < grid[0].size() && seen[r][c + 1] == -1 && grid[r][c+1] == 1){
                            q.push({r, c + 1});
                            seen[r][c + 1] = 1;
                        }
                    }

                    maxArea = max(maxArea, area);
                }
            }
        }

        return maxArea;
    }
};
