#Setup Variables
USER		:=$(shell echo `whoami`)
PROJECT		:=$(shell echo `pwd`)
SRC		:=./src
PYTHON		:=/usr/bin/python


display_setup:
	@echo "Project Path = $(PROJECT)";
	@echo "User = $(USER)";
	@echo "Python Path = $(PYTHON)";

run:	display_setup
	python ${SRC}/guessingGame.py
