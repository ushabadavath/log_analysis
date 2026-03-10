from collections import defaultdict, Counter

def analyze_logs(file_path):
    user_actions = defaultdict(int)
    action_count = Counter()

    # Read file line by line for large file efficiency
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            timestamp, user_id, action = line.split(",")

            # Count user activity
            user_actions[user_id] += 1

            # Count action frequency
            action_count[action] += 1

    # Find most active user
    most_active_user = max(user_actions.items(), key=lambda x: x[1])[0]

    # Find most common action
    most_common_action = action_count.most_common(1)[0][0]

    print("Most Active User:", most_active_user)
    print("Most Common Action:", most_common_action)


if __name__ == "__main__":
    analyze_logs("logs.txt")