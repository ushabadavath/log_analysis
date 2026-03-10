# log_analysis
Approach

To solve the log analysis problem, the program processes the log file and computes the most active user and the most common action using efficient data structures.

Step 1: Read the Log File

The program opens the log file and reads it line by line instead of loading the entire file into memory.
This approach ensures the program can handle very large log files efficiently.

Time Complexity: O(n)
Where n is the number of log entries.

Step 2: Parse Each Log Entry

Each line in the log file follows the format:

timestamp,user_id,action

Example:

10:01,user1,login

The program splits each line using a comma , to extract:

timestamp

user_id

action

Time Complexity: O(1) per log entry.

Step 3: Count User Activity

A dictionary (hash map) is used to store the number of actions performed by each user.

Example structure:

user_actions = {
  "user1": 2,
  "user2": 2,
  "user3": 1
}

Each time a user appears in the log, their count is incremented.

Time Complexity: O(1) per update
Total: O(n)

Step 4: Count Action Frequency

Another dictionary (or Counter) is used to track how many times each action appears.

Example structure:

action_count = {
  "login": 2,
  "search": 2,
  "purchase": 1
}

Each action occurrence increases its frequency.

Time Complexity: O(1) per update
Total: O(n)

Step 5: Find the Most Active User

After processing all log entries, the program identifies the user with the highest number of actions.

Time Complexity: O(u)

Where u is the number of unique users.

Step 6: Find the Most Common Action

The program then identifies the action that appears most frequently in the logs.

Time Complexity: O(a)

Where a is the number of unique actions.

Step 7: Display the Results

Finally, the program prints:

Most Active User: user1
Most Common Action: search

Time Complexity: O(1)

Overall Time Complexity

The overall time complexity of the program is:

O(n)

Where n is the total number of log entries.

This approach is efficient and scalable for large log files.
