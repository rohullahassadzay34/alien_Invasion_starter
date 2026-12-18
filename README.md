Alien Invasion — Track 1: Custom Game Mechanics

Author: Rohullah Assadzay
Course: Python Programming
Project: Alien Invasion Final Project

Project Overview

Alien Invasion is a 2D space shooter developed using Python and Pygame. This project extends the original in-class tutorial by introducing custom gameplay mechanics.

Milestone 1 — Core Gameplay Mechanics

Implemented Features

Four-direction ship movement.

Diagonal movement.

Boundary clamping to keep the ship within the screen.

Three selectable firing modes.

Configurable projectile velocities and starting positions.

Maximum projectile capacity management.

Automatic removal of offscreen bullets.

Running the Game

From the project directory, run:

python alien_invasion.py

Milestone 1 Demonstration

Milestone_1_Demo: [(https://drive.google.com/file/d/1nE9Avk6usQEKjfWHeEDnmT1YvXxTcbwd/view?usp=sharing)]


Milestone 2 — Fleet and Collision Logic

Implemented Features

Dynamic alien fleet generation.

Two different alien movement behaviors: standard and sinusoidal wave movement.

Randomized enemy firing.

Enemy firing cooldown and projectile capacity management.

Independent player and enemy projectile systems.

Automatic removal of offscreen enemy projectiles.

Collision detection between player projectiles, aliens, enemy projectiles, and the player's ship.

Three-life player health system and game-over condition.

Automatic fleet regeneration.

Projectile cleanup and firing cooldown reset after losing a life.

Progressive difficulty scaling through increased movement and projectile speeds and reduced enemy firing intervals.

New Modules

enemy_bullet.py — Represents individual projectiles fired by aliens.

enemy_arsenal.py — Manages enemy projectile creation, randomized firing, cooldowns, movement, and rendering.
Milestone 2 Demonstration

Milestone_2_Demo: [(https://drive.google.com/file/d/16j7x0TtxlLUlOQSmOVRH4ApuKsGCkXyp/view?usp=sharing)]


FinalMilestone Short Demo: [https://drive.google.com/file/d/1_MlfAJNACiZu4TNGMOuZ0QMnPoktbsML/view?usp=sharing]



Final Presentation Reflection : [https://drive.google.com/file/d/1oW6t0dn0nq6qY1LsF9BeMmrlgDj-ozWK/view?usp=sharing]