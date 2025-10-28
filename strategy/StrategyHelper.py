import numpy as np
import math

class StrategyHelper:

    @staticmethod
    def getDynamicFormation(ball_ops):
        ball_x=ball_ops[0]
        ball_y=ball_ops[1]

        ball_x_limit=max(min(ball_x,5)-10)

        positions =[
            [-13,0],
            [ball_x_limit-5,-4]
            [ball_x_limit-5,4],
            [ball_x_limit-1,-5],
            [ball_x_limit-1,5],
        ]

        return positions

    @staticmethod
    def findBestPass(my_pos,teammate_positions,opp_positions,player_unum):
        best_score=-999
        best_unum= None
        best_pos = None

        for i ,teammate_pos in enumerate(teammate_positions):
            if teammate_pos is None:
                continue
            unum=i+1

            if unum==player_unum:
                continue

            dist=np.linalg.norm(teammate_pos-my_pos)

            if dist <2 or dist > 12:
                continue

            forward_score=(teammate_pos[0]+15) /30 *10

            min_opp_dist=999
            for opp_pos in opp_positions:
                if opp_pos is None:
                    continue

                opp_dist=np.linalg.norm(teammate_pos-opp_pos)
                min_opp_dist=min(min_opp_dist,opp_dist)

            oppennes_score=min(min_opp_dist*2,10)

            distamce_score= 10-(dist/12) *5

            total_ascore= forward_score*0.4 + oppennes_score*0.4 + distamce_score*0.2

            if total_ascore > best_score:
                best_score=total_ascore
                best_unum=unum
                best_pos=teammate_pos

        should_pass=best_score>4

        return best_unum,best_pos,should_pass

    @staticmethod
    def shouldShoot(ball_pos):
        goal_pos=np.array([15,0])
        dist_to_goal=np.linalg.norm(ball_pos - goal_pos)

        return dist_to_goal < 10

    @staticmethod
    def getDefensivePosition(player_unum,ball_pos):

        if player_unum==1:
            y_offset= np.clip(ball_pos[1]*0.2,-2,2)

            return np.array([-14,y_offset])

        elif player_unum in [2,3]:
            x_pos= min(ball_pos[0]-3,-7)
            y_pos= -3 if player_unum==2 else 3

            return np.array([x_pos,y_pos])

        else:
            x_pos=ball_pos[0]-4
            y_pos=4 if player_unum==4 else 4

            return np.array([x_pos,y_pos])

    @staticmethod
    def countOpponents(position, opp_pos, radius=3):
        count=0
        for opp in opp_pos:
            if opp is None:
                continue
            dist=np.linalg.norm(position - opp)
            if dist <radius:
                count+=1

        return count
