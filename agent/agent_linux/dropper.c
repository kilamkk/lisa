#include <stdio.h>
#include <stdlib.h>
#include <dirent.h>
#include <string.h>
#include <ctype.h>
#include <stdbool.h>

bool is_pid(char *str) {
	while (*str) {
		if (!isdigit(*str)) {
		       return false;
		}
		str++;
	}
 	return true;
}	

int find_target_process(char* name) {
	DIR *dir = opendir("/proc");
	struct dirent *entry;
	while ((entry = readdir(dir)) != NULL) {
		bool pid = is_pid(entry->d_name);
		if (!pid) {
			continue;
		}
		char path[256];
        	snprintf(path, sizeof(path), "/proc/%s/status", entry->d_name);
	}
}
int main() {
	char name[10] = "Hyprland\0";
	for (int i = 0; i < 10; i++){
		printf("%c", name[i]);
	}
	printf("\n");
	find_target_process(name);
	return 0;
}
