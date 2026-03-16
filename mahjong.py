#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
麻将游戏 - Windows桌面版
使用Tkinter开发（Python内置，无需额外安装）
"""

import tkinter as tk
from tkinter import messagebox
import random

# 牌定义
class Tile:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value
        self.visible = True
        
    def __str__(self):
        return f"{self.suit}{self.value}"
    
    def get_display(self):
        if self.suit == '万':
            return f"{self.value}万"
        elif self.suit == '筒':
            return f"{self.value}筒"
        elif self.suit == '条':
            return f"{self.value}条"
        elif self.suit == '东':
            return "东"
        elif self.suit == '南':
            return "南"
        elif self.suit == '西':
            return "西"
        elif self.suit == '北':
            return "北"
        elif self.suit == '中':
            return "中"
        elif self.suit == '发':
            return "发"
        elif self.suit == '白':
            return "白"
        elif self.suit == '花':
            flowers = ['春', '夏', '秋', '冬', '梅', '兰', '菊', '竹']
            return flowers[self.value - 1]
        return f"{self.suit}{self.value}"
    
    def get_color(self):
        if self.suit == '万':
            return '#d32f2f'
        elif self.suit == '筒':
            return '#1976d2'
        elif self.suit == '条':
            return '#388e3c'
        return '#212121'

def create_tiles():
    tiles = []
    # 万子
    for i in range(1, 10):
        for _ in range(4):
            tiles.append(Tile('万', i))
    # 筒子
    for i in range(1, 10):
        for _ in range(4):
            tiles.append(Tile('筒', i))
    # 条子
    for i in range(1, 10):
        for _ in range(4):
            tiles.append(Tile('条', i))
    # 风牌
    for wind in ['东', '南', '西', '北']:
        for _ in range(4):
            tiles.append(Tile(wind, 1))
    # 字牌
    for honor in ['中', '发', '白']:
        for _ in range(4):
            tiles.append(Tile(honor, 1))
    # 花牌
    for i in range(1, 9):
        tiles.append(Tile('花', i))
    return tiles

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.discards = []
        
    def draw_tile(self, tile):
        self.hand.append(tile)
        
    def sort_hand(self):
        order = {'花': 0, '东': 1, '南': 2, '西': 3, '北': 4, 
                 '中': 5, '发': 6, '白': 7, '条': 8, '筒': 9, '万': 10}
        self.hand.sort(key=lambda t: (order.get(t.suit, 10), t.value))
        
    def discard(self, index):
        if 0 <= index < len(self.hand):
            tile = self.hand.pop(index)
            self.discards.append(tile)
            return tile
        return None

class MahjongGame:
    def __init__(self, root):
        self.root = root
        self.root.title("麻将游戏 - Mahjong")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2e7d32')
        
        self.tiles = create_tiles()
        random.shuffle(self.tiles)
        
        self.players = [Player("电脑(上家)"), Player("电脑(对家)"), Player("电脑(下家)"), Player("玩家")]
        self.current_player = 3
        self.selected_index = None
        
        # 发牌
        for player in self.players:
            for _ in range(13):
                if self.tiles:
                    player.draw_tile(self.tiles.pop())
            player.sort_hand()
        
        self.dora = self.tiles.pop() if self.tiles else None
        
        self.create_ui()
        self.update_display()
        
    def create_ui(self):
        # 顶部框架 - 宝牌和对家信息
        top_frame = tk.Frame(self.root, bg='#1b5e20', height=80)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(top_frame, text="宝牌:", fg='#ffd700', bg='#1b5e20', font=('SimHei', 12)).pack(side=tk.LEFT, padx=10)
        self.dora_label = tk.Label(top_frame, text="", fg='#ffd700', bg='#1b5e20', font=('SimHei', 16, 'bold'))
        self.dora_label.pack(side=tk.LEFT)
        
        tk.Label(top_frame, text="剩余:", fg='white', bg='#1b5e20', font=('SimHei', 12)).pack(side=tk.RIGHT, padx=10)
        self.remaining_label = tk.Label(top_frame, text="", fg='white', bg='#1b5e20', font=('SimHei', 12))
        self.remaining_label.pack(side=tk.RIGHT)
        
        # 中间框架 - 牌桌和其他玩家
        middle_frame = tk.Frame(self.root, bg='#2e7d32')
        middle_frame.pack(fill=tk.BOTH, expand=True, padx=10)
        
        # 对家（上方）
        self.opponent_top_frame = tk.Frame(middle_frame, bg='#2e7d32')
        self.opponent_top_frame.pack(fill=tk.X)
        tk.Label(self.opponent_top_frame, text="对家", fg='white', bg='#2e7d32').pack()
        self.opponent_top_tiles = tk.Label(self.opponent_top_frame, text="", fg='white', bg='#2e7d32')
        self.opponent_top_tiles.pack()
        
        # 上下家（中间行）
        middle_row = tk.Frame(middle_frame, bg='#2e7d32')
        middle_row.pack(fill=tk.BOTH, expand=True)
        
        # 上家（左侧）
        left_frame = tk.Frame(middle_row, bg='#2e7d32')
        left_frame.pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(left_frame, text="上家", fg='white', bg='#2e7d32').pack()
        self.opponent_left_tiles = tk.Label(left_frame, text="", fg='white', bg='#2e7d32')
        self.opponent_left_tiles.pack()
        
        # 牌桌中央
        center_frame = tk.Frame(middle_row, bg='#1b5e20', width=400, height=200)
        center_frame.pack(side=tk.LEFT, expand=True, padx=20, pady=20)
        center_frame.pack_propagate(False)
        tk.Label(center_frame, text="牌 桌", fg='#4caf50', bg='#1b5e20', font=('SimHei', 24)).place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # 下家（右侧）
        right_frame = tk.Frame(middle_row, bg='#2e7d32')
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)
        tk.Label(right_frame, text="下家", fg='white', bg='#2e7d32').pack()
        self.opponent_right_tiles = tk.Label(right_frame, text="", fg='white', bg='#2e7d32')
        self.opponent_right_tiles.pack()
        
        # 底部框架 - 玩家区域
        bottom_frame = tk.Frame(self.root, bg='#1b5e20', height=300)
        bottom_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # 当前玩家显示
        self.turn_label = tk.Label(bottom_frame, text="", fg='#ffd700', bg='#1b5e20', font=('SimHei', 14))
        self.turn_label.pack(pady=5)
        
        # 玩家手牌
        self.hand_frame = tk.Frame(bottom_frame, bg='#1b5e20')
        self.hand_frame.pack(pady=10)
        
        # 玩家打出的牌
        tk.Label(bottom_frame, text="打出:", fg='white', bg='#1b5e20').pack()
        self.discard_frame = tk.Frame(bottom_frame, bg='#1b5e20')
        self.discard_frame.pack(pady=5)
        
        # 操作提示
        self.tip_label = tk.Label(bottom_frame, text="点击选择一张牌，然后点击右侧区域打牌", fg='#81d4fa', bg='#1b5e20', font=('SimHei', 10))
        self.tip_label.pack(pady=5)
        
        # 右侧操作区域
        action_frame = tk.Frame(self.root, bg='#2e7d32')
        action_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.discard_button = tk.Button(action_frame, text="打 牌", command=self.discard_tile, 
                                        bg='#ff5722', fg='white', font=('SimHei', 14), width=10)
        self.discard_button.pack(side=tk.RIGHT, padx=10)
        
        self.draw_button = tk.Button(action_frame, text="摸 牌", command=self.draw_from_wall,
                                     bg='#4caf50', fg='white', font=('SimHei', 14), width=10)
        self.draw_button.pack(side=tk.RIGHT, padx=10)
        
    def update_display(self):
        # 更新宝牌
        if self.dora:
            self.dora_label.config(text=self.dora.get_display())
        
        # 更新剩余牌数
        self.remaining_label.config(text=f"{len(self.tiles)} 张")
        
        # 更新当前玩家
        player = self.players[self.current_player]
        self.turn_label.config(text=f"当前: {player.name}")
        
        # 更新其他玩家显示
        self.opponent_top_tiles.config(text=f"{len(self.players[1].hand)}张")
        self.opponent_left_tiles.config(text=f"{len(self.players[0].hand)}张")
        self.opponent_right_tiles.config(text=f"{len(self.players[2].hand)}张")
        
        # 绘制玩家手牌
        for widget in self.hand_frame.winfo_children():
            widget.destroy()
        
        player = self.players[3]
        for i, tile in enumerate(player.hand):
            btn = tk.Button(self.hand_frame, text=tile.get_display(), 
                          font=('SimHei', 14), width=4, height=2,
                          bg='#ffffff' if self.selected_index != i else '#ffeb3b',
                          fg=tile.get_color(),
                          command=lambda idx=i: self.select_tile(idx))
            btn.pack(side=tk.LEFT, padx=2)
        
        # 绘制打出的牌
        for widget in self.discard_frame.winfo_children():
            widget.destroy()
        
        for tile in player.discards[-12:]:
            lbl = tk.Label(self.discard_frame, text=tile.get_display(), 
                          font=('SimHei', 10), width=3, height=1,
                          bg='#c8e6c9', fg=tile.get_color())
            lbl.pack(side=tk.LEFT, padx=1)
        
        # 如果是玩家回合，启用按钮
        if self.current_player == 3:
            self.draw_button.config(state=tk.NORMAL)
        else:
            self.draw_button.config(state=tk.DISABLED)
            self.discard_button.config(state=tk.DISABLED)
            # 自动进行电脑回合
            self.root.after(500, self.computer_turn)
    
    def select_tile(self, index):
        self.selected_index = index
        self.update_display()
    
    def discard_tile(self):
        if self.selected_index is not None:
            player = self.players[3]
            if 0 <= self.selected_index < len(player.hand):
                tile = player.discard(self.selected_index)
                print(f"打出: {tile}")
                self.selected_index = None
                self.next_player()
    
    def draw_from_wall(self):
        if self.current_player == 3 and self.tiles:
            player = self.players[3]
            tile = self.tiles.pop()
            player.hand.append(tile)
            player.sort_hand()
            self.update_display()
            messagebox.showinfo("摸牌", f"摸到: {tile.get_display()}")
    
    def next_player(self):
        self.current_player = (self.current_player + 1) % 4
        self.update_display()
    
    def computer_turn(self):
        if self.current_player == 3:
            return
            
        # 电脑摸牌
        if self.tiles:
            tile = self.tiles.pop()
            self.players[self.current_player].hand.append(tile)
        
        # 电脑打牌（随机）
        if self.players[self.current_player].hand:
            idx = random.randint(0, len(self.players[self.current_player].hand) - 1)
            tile = self.players[self.current_player].discard(idx)
            print(f"{self.players[self.current_player].name} 打出: {tile}")
        
        self.next_player()

def main():
    root = tk.Tk()
    game = MahjongGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()