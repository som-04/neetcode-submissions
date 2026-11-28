class Solution {
    vector<vector<int>> res;

   public:
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> path;
        backtrack(0, path, nums);
        return res;
    }

   private:
    void backtrack(int i, vector<int>& path, vector<int>& nums) {
        if (i == nums.size()) {
            res.push_back(path);
            return;
        }

        path.push_back(nums[i]);
        backtrack(i + 1, path, nums);
        path.pop_back();
        backtrack(i + 1, path, nums);
    }
};
