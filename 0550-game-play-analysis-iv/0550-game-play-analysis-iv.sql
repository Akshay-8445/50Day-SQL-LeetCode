# Write your MySQL query statement below
select round(count(Distinct player_id)/(select count(Distinct player_id) from activity ),2) as fraction
from Activity
where (player_id, date_sub(event_date, interval 1 day)) IN(select player_id, MIN(event_date) as first_login
from Activity
group by player_id)
