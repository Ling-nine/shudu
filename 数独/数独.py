import pygame,time,sys
from random import shuffle, randrange
from pygame.locals import *
import 数独生成

board = [[],[],[],[],[],[],[],[],[]]

def sudoku(board_number):
     global board
     board = [[],[],[],[],[],[],[],[],[]]
     pygame.init()
     size = 700,600
     screen = pygame.display.set_mode(size)
     pygame.display.set_caption('数独')
     background = pygame.image.load("背景.PNG").convert()
     numr = pygame.image.load('数字框.png').convert()
     text = pygame.font.SysFont('SimHei',32)
     nums = []
     nums_new = []
     afinish = [0,0,0,0,0,0,0,0,0]
     ero = False
     redshow = False
     #固定
     f = open('数独.txt','r')
     all_board = f.readlines()
     f.close()
     for s in range(len(all_board)):
          if str(all_board[s])== str(board_number)+'\n':
               for z in range(9):
                    for v in range(9):
                         board[z].append(all_board[s+1][v+z*9])
               break
     #随机
     board = 数独生成.get()
     
     color1 = (0,0,255)
     color2 = (0,0,255)
     color3 = (0,0,255)
     color4 = (0,0,255)
     x,y = 1000,1000
     px,py = -10000000,10000000
     m = 0
     numrs = ['1','2','3','4','5','6','7','8','9']
     for i in range(9):
          for j in range(9):
               if board[i][j] != '.':
                    nums.append([text.render(board[i][j],1,(0,0,0)),(j*50+16,i*50+11)])

     while True:
          #操作检测
          for event in pygame.event.get():
               if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
               if event.type == KEYDOWN:
                    if 1073741913 <= event.key <= 1073741921:
                         m = event.key - 1073741912
                         px = (m-1)*50
                    if 49 <= event.key <= 57:
                         m = event.key - 48
                         px = (m-1)*50
                    
               if event.type == MOUSEMOTION:
                    x = pygame.mouse.get_pos()[0]
                    y = pygame.mouse.get_pos()[1]
                    color1 = (0,0,255)
                    color2 = (0,0,255)
                    color4 = (0,0,255)
                    if redshow:
                         color3 = (255,0,0)
                    else:
                         color3 = (0,0,255)
               if 500 < x < 614:
                         if 80 < y < 120:color1 = (255,255,0)
                         if 160 < y < 200:color2 = (255,255,0)
                         if 240 < y < 280:color3 = (255,255,0)
                         if 320 < y < 360:color4 = (255,255,0)
               if event.type ==  MOUSEBUTTONDOWN:
                    #再来一局
                    if color1[0] or (500 < pygame.mouse.get_pos()[0] < 614 and 80 < pygame.mouse.get_pos()[1] < 120):
                         board_number += 1
                         if board_number+1 > len(all_board)//2:
                              board_number = 0
                         sudoku(board_number)
                    #重新开始
                    if color2[0]:sudoku(board_number)
                    #计算机解
                    if color4[0]:
                         solve()
                         for i in range(9):
                              for j in range(9):
                                   if len(board[j][i])==2:
                                        nums_new.append([text.render(board[j][i][1:],1,(34,177,76)),(i*50+16,j*50+11)])
                    #显示可选
                    if color3 == (255,255,0):
                         redshow = not redshow
                    
                    if 500 < y < 550 and 0 < x < 500:
                         px = pygame.mouse.get_pos()[0]
                         py = pygame.mouse.get_pos()[1]
                         m = px//50+1
                    elif x > 450 or y > 450:
                         px,py = -10000000,10000000
                         m = 0
                    if x<450 and y<450 and m:
                         if board[y//50][x//50][0] == '.':
                              nums_new = []
                              l = 1
                              #删除填入内容
                              if m ==10 or event.button == 3:
                                   if board[y//50][x//50][-1] != '.' and finish[int(board[y//50][x//50][-1])-1]!= []:
                                        finish[int(board[y//50][x//50][-1])-1].pop(0)
                                   board[y//50][x//50] = '.'
                              elif board[y//50][x//50] == '.':
                                   board[y//50][x//50]+=str(m)
                                   if not isValidSudoku(board):
                                        board[y//50][x//50]='.'
                                        ero = True
                                        bx,by = x//50*50+4-x//150,y//50*50+4-y//150
                              #添加输入
                              for i in range(9):
                                   for j in range(9):
                                        if len(board[j][i])==2:
                                             nums_new.append([text.render(board[j][i][1:],1,(34,177,76)),(i*50+16,j*50+11)])
               if event.type ==  MOUSEBUTTONUP:
                    ero = False
          #显示
          screen.fill((255,255,255))
          screen.blit(background, (0,0))
          screen.blit(numr, (0,500))
          dx = -100 if x > 450 else x//50*50+4-x//150
          dy = -100 if y > 450 else y//50*50+4-y//150
          pygame.draw.rect(screen,(239,239,176),(dx,dy,46,46),0)
          pygame.draw.rect(screen,(255,0,0),(px//50*50-px//180,502,53,53),4)
          if ero:
               pygame.draw.rect(screen,(255,0,0),(bx,by,46,46),0)
          #显示不可选区域
          finish = [[],[],[],[],[],[],[],[],[]]
          for a in range(len(board)):
               for b in range(len(board[a])):
                    if redshow and (str(m)in board[a] or '.'+str(m) in board[a]):
                         pygame.draw.rect(screen,(255,219,219),(b*50+4-b//3,a*50+4-a//3,46,46),0)
                    if board[a][b][-1] == str(m):
                         finish[m-1].append(board[a][b])
                         if redshow:
                              for at in range(9):
                                   pygame.draw.rect(screen,(255,219,219),(b*50+4-b//3,at*50+4-at//3,46,46),0)
                              for xa in range(3):
                                   for xb in range(3):
                                        pygame.draw.rect(screen,(255,219,219),((b//3*3+xb)*50+4-b//3,(a//3*3+xa)*50+4-a//3,46,46),0)
                         pygame.draw.rect(screen,(255,0,0),(b*50+4-b//3,a*50+4-a//3,46,46),2)

          #文本
          screen.blit(text.render('序号: '+str(board_number+1),1,(0,0,255)),(500,0))
          screen.blit(text.render('再来一局',1,color1),(500,80))
          screen.blit(text.render('重新开始',1,color2),(500,160))
          screen.blit(text.render('显示可选',1,color3),(500,240))
          screen.blit(text.render('计算机解',1,color4),(500,320))
          #填充度
          for s in range(9):
               if len(finish[s]) == 9:
                    afinish[s] = 1
               if afinish[s] == 1:
                    pygame.draw.rect(screen,(150,255,150),(s*50+4-s//3,505,46,46),0)
          if list(set(afinish))== [1]:
               screen.blit(text.render('胜利',1,(255,128,0)),(500,400))
               redshow = False
               m = 0
          #显示数字框
          if m == 10:screen.blit(text.render('X',1,(255,0,0)),(x-15,y-20))
          elif m:screen.blit(text.render(str(m),1,(0,0,0)),(x-15,y-20))
          for ns in range(len(numrs)):
               screen.blit(text.render(numrs[ns],1,(0,0,0)),(ns*50+16,510))
               
          #数独盘
          for n in nums+nums_new:#显示数字
               screen.blit(n[0],n[1])
          #更新图像
          pygame.display.flip()
          #延迟2毫秒
          pygame.time.delay(2)

def isValidSudoku(board):#判断是否有效
     x=[[],[],[],[],[],[],[],[],[]]
     for i in range(len(board)):
          a=board[i].copy()
          listvaluedel(a,'.')
          new_list = []
          for c in a:
               if c not in new_list:
                    new_list.append(c)
          #横判断
          if a != new_list:return False
          for j in range(len(board[i])):#纵判断
               a = board[j][i][1:] if len(board[j][i])==2 else board[j][i]
               if a in x[i] and a != '.':return False
               x[i].append(a)
     #九宫格判断
     x=[[],[],[],[],[],[],[],[],[]]
     for i in range(9):
          for j in range(9):
               x[j//3+i//3*3].append(board[i][j])
     for i in range(9):
          a = x[i].copy()
          listvaluedel(a,'.')
          new_list = []
          for c in a:
               if c not in new_list:
                    new_list.append(c)
          if a != new_list:return False
     return True

def listvaluedel(list_i,value):#列表元素删除
     j = 0 
     for i in range(len(list_i)):
          if list_i[j] == value:
               list_i.pop(j)
          elif value in list_i[j]:
               list_i[j] = list_i[j][1:]
               j += 1
          else:
               j += 1


def solve():
     global board
     for i in range(9):
          for j in range(9):
               if board[i][j] == '.':
                    for k in range(1,10):
                         if isValid(board,i,j,k):
                              board[i][j] = '.'+str(k)
                              if solve():return True
                              board[i][j] = "."
                    return False
     return True

def isValid(board, row, col, target):
     for idx in range(len(board)):
          if board[idx][col][-1] == str(target):
               return False
          if board[row][idx][-1] == str(target):
               return False
          box_row, box_col = (row // 3) * 3 + idx // 3, (col // 3) * 3 + idx % 3
          if board[box_row][box_col][-1] == str(target):
               return False
     return True

     
if __name__ == '__main__':
     sudoku(0)
