import subprocess

def git_grep_recent_commits(repo, commit_range, search_term):
    cmd = 'git log --oneline --no-merges {}..{} | grep -i {}'.format(commit_range, repo)
    result = subprocess.check_output(cmd, shell=True).decode('utf-8')
    return [line for line in result.splitlines() if search_term in line]

if __name__ == '__main__':
    print(git_grep_recent_commits('my-repo', 'master', 'fix'))