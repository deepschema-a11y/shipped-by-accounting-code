# scheduled_tasks.ps1 - scheduled tasks that run as a named user account
Get-ScheduledTask |
  Where-Object { $_.Principal.UserId -and
                 $_.Principal.UserId -notmatch 'SYSTEM|LOCAL SERVICE|NETWORK SERVICE' } |
  Select-Object TaskName, TaskPath,
                @{n='User';e={$_.Principal.UserId}},
                @{n='Runs';e={($_.Actions | ForEach-Object Execute) -join '; '}}
