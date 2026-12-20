#include <stdio.h>
#include <stdlib.h>
#include <windows.h> // 用来让程序暂停一小会儿，有动画感

int main() {
    system("chcp 65001"); // 防乱码
    system("cls");        // 清屏

    // 火箭初始状态变量
    int fuel = 100;        // 燃料（单位）
    float altitude = 0.0;  // 当前高度（公里）
    float speed = 0.0;     // 当前速度（公里/秒）
    float gravity = 0.5;   // 重力加速度（为了好玩，设得比较大）
    float thrust = 0.0;    // 本次输入的推力

    printf("==================================\n");
    printf("      🚀 C语言文字版火箭发射       \n");
    printf("==================================\n");
    printf("初始状态：燃料 %d，高度 0 km\n\n", fuel);

    // 游戏主循环：只要燃料没耗尽，就继续飞
    while (fuel > 0) {
        printf("当前状态 -> 高度: %.1f km | 速度: %.1f km/s | 剩余燃料: %d\n", altitude, speed, fuel);
        printf("请输入本次推力 (0 - 10，输入负数会减速): ");
        
        // 读取玩家输入的推力
        scanf("%f", &thrust);

        // 物理引擎计算（如果你之前做过pygame，这套逻辑很熟悉）
        // 1. 限制推力不能超过剩余的燃料 (如果在现实里，推力太大会直接炸掉)
        if (thrust > fuel) {
            printf("警告！推力不能超过剩余燃料！强制降为 %d\n", fuel);
            thrust = fuel;
        }

        // 2. 消耗燃料
        fuel = fuel - (int)thrust; 

        // 3. 计算加速度 = 推力 - 重力
        float acceleration = thrust - gravity;

        // 4. 更新速度 (v = v0 + a*t)
        speed = speed + acceleration;

        // 5. 限制：如果燃料耗尽且速度小于0，火箭会落地，不能再往地底下钻
        if (speed < 0 && fuel == 0) {
            speed = 0; // 停在地面
        }

        // 6. 更新高度 (h = h0 + v*t)
        altitude = altitude + speed;

        // 如果火箭落回地面（高度小于0），强制停在地面
        if (altitude < 0) {
            altitude = 0;
            speed = 0;
            printf("🚨 火箭坠毁！砸在了地面上！\n");
            break; // 退出循环，游戏结束
        }

        system("cls"); // 每次计算完清空屏幕，模拟动画刷新
    }

    // 游戏结束结算
    printf("\n============= 任务结束 =============\n");
    printf("最终高度: %.2f 公里\n", altitude);
    if (altitude > 100) {
        printf("🎉 恭喜！火箭成功进入近地轨道！\n");
    } else if (altitude > 10) {
        printf("👍 不错！亚轨道飞行成功！\n");
    } else {
        printf("💀 火箭没能飞起来...下次加大推力吧！\n");
    }
    printf("==================================\n");
    
    system("pause"); // 按任意键关闭
    return 0;
}