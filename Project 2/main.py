class UMDLoader:
    def __init__(self, All_number_of_trains, All_number_of_planes, train_items, plane_items, train_dest, plane_dest):
        # Initialize train and plane-related variables
        self.All_number_of_trains = All_number_of_trains
        self.All_number_of_planes = All_number_of_planes
        self.train_items = train_items
        self.plane_items = plane_items
        self.train_destinations = train_dest
        self.plane_destinations = plane_dest
        self.train_stacks = [[] for _ in range(All_number_of_trains)]  # Stack for each train
        self.plane_queue = []  # Single queue for planes
        self.train_times = [0] * All_number_of_trains
        self.plane_times = [0] * All_number_of_planes

    def load_trains(self):
        for item in self.train_destinations:
            self.train_stacks[item - 1].append(item)  # Code source from ChatGPT
            time_to_load = 2 * item
            self.train_times[item - 1] += time_to_load

    def load_planes(self):
        for item in self.plane_destinations:
            self.plane_queue.append(item)  # Code source from ChatGPT
            time_to_load = 10 * item
            self.plane_times[item - 1] += time_to_load

    # Code source from ChatGPT
    def get_completion_times(self):
        train_completion_times = [time for time in self.train_times if time > 0]
        plane_completion_times = [time for time in self.plane_times if time > 0]
        return train_completion_times, plane_completion_times


# Reading input one step at a time
All_number_of_trains = int(input("Enter the total number of trains: "))
All_number_of_planes = int(input("Enter the total number of planes: "))
All_items_number_for_train = int(input("Enter the total number of items to be loaded into trains: "))
All_items_number_for_plane = int(input("Enter the total number of items to be loaded into planes: "))

train_items = list(map(int, input(f"Enter {All_number_of_trains} space-separated train items: ").split())) #-Code Source Chatgpt
plane_items = list(map(int, input(f"Enter {All_number_of_planes} space-separated plane items: ").split()))
train_destinations = list(map(int, input(f"Enter {All_items_number_for_train} space-separated train destinations: ").split()))
plane_destinations = list(map(int, input(f"Enter {All_items_number_for_plane} space-separated plane destinations: ").split()))

# Create UMDLoader instance and process loading - Code Source by Chatgpt
loader = UMDLoader(All_number_of_trains, All_number_of_planes, train_items, plane_items, train_destinations, plane_destinations)
loader.load_trains()
loader.load_planes()

# Output results
train_times, plane_times = loader.get_completion_times()
print(" ".join(map(str, train_times)))
print(" ".join(map(str, plane_times)))