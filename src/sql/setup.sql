DROP TABLE IF EXISTS Movies;

CREATE TABLE Movies (
MovieID int PRIMARY KEY,
Name varchar(255),
Year int,
Rating int,
Image varchar(255)
);

INSERT INTO Movies
VALUES
(1, 'Dr. No', 1962, 95, 'dr._no.jpg'),
(2, 'From Russia with Love', 1963, 97, 'from_russia_with_love.jpg'),
(3, 'Goldfinger', 1964, 99, 'goldfinger.jpg'),
(4, 'Thunderball', 1965, 83, 'thunderball.jpg'),
(5, 'You Only Live Twice', 1967, 74, 'you_only_live_twice.jpg'),
(6, 'On Her Majesty''s Secret Service', 1969, 80, 'on_her_majesty''s_secret_service.jpg'),
(7, 'Diamonds Are Forever', 1971, 63, 'diamonds_are_forever.jpg'),
(8, 'Live and Let Die', 1973, 65, 'live_and_let_die.jpg'),
(9, 'The Man With the Golden Gun', 1974, 43, 'the_man_with_the_golden_gun.jpg'),
(10, 'The Spy Who Loved Me', 1977, 83, 'the_spy_who_loved_me.jpg'),
(11, 'Moonraker', 1979, 60, 'moonraker.jpg'),
(12, 'For Your Eyes Only', 1981, 67, 'for_your_eyes_only.jpg'),
(13, 'Octopussy', 1983, 41, 'octopussy.jpg'),
(14, 'A View to a Kill', 1985, 38, 'a_view_to_a_kill.jpg'),
(15, 'The Living Daylights', 1987, 77, 'the_living_daylights.jpg'),
(16, 'Licence to Kill', 1989, 79, 'licence_to_kill.jpg'),
(17, 'GoldenEye', 1995, 80, 'goldeneye.jpg'),
(18, 'Tomorrow Never Dies', 1997, 57, 'tomorrow_never_dies.jpg'),
(19, 'The World Is Not Enough', 1999, 50, 'the_world_is_not_enough.jpg'),
(20, 'Die Another Day', 2002, 56, 'die_another_day.jpg'),
(21, 'Casino Royale', 2006, 94, 'casino_royale.jpg'),
(22, 'Quantum of Solace', 2008, 63, 'quantum_of_solace.jpg'),
(23, 'Skyfall', 2012, 92, 'skyfall.jpg'),
(24, 'Spectre', 2015, 63, 'spectre.jpg'),
(25, 'No Time to Die', 2021, 83, 'no_time_to_die.jpg');