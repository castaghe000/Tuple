# player position on a grid (x, y)
player_position = (10,20)
cursor_position = (50, )
empty_tuple = ()
player_position_3d = (10,20, 15) # x,y,z
#indexes (indices)    0  1   2

print(f"Player position is at {player_position}")
print(f"Cursor position is at {cursor_position}")
print(f"Empty tuple is at {empty_tuple}")
print(f"3D Player position is at {player_position_3d}")
print(f"3d Player x Position is at {player_position_3d[0]}")

for index in range(3):

    print(f"Index #{index}: {player_position_3d[index]}")
new_player_position_3d = (player_position_3d[0] + 5, player_position_3d[1], player_position_3d[2])
print(f"New Player position is at {new_player_position_3d}")
player_position_3d = new_player_position_3d[0] + 5, new_player_position_3d[1], player_position_3d[2]
print(f"New Player position is at {new_player_position_3d}")
