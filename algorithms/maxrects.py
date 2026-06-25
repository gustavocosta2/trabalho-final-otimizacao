from models import ShipHold, Container
from visualization import plot_ship_hold

class FreeSpace:
    def __init__(self, width, height, length, x=0, y=0, z=0):
        self.width = width
        self.height = height
        self.length = length
        self.x = x
        self.y = y
        self.z = z

    @property
    def volume(self):
        return self.width * self.height * self.length

    def fits(self, container):
        return (container.width <= self.width and 
                container.height <= self.height and 
                container.length <= self.length)

    def intersects(self, other):
        return not (
            self.x + self.width <= other.x or
            other.x + other.width <= self.x or
            self.y + self.height <= other.y or
            other.y + other.height <= self.y or
            self.z + self.length <= other.z or
            other.z + other.length <= self.z
        )

    def contains(self, other):
        return (self.x <= other.x and
                self.y <= other.y and
                self.z <= other.z and
                self.x + self.width >= other.x + other.width and
                self.y + self.height >= other.y + other.height and
                self.z + self.length >= other.z + other.length)

def maxrects_3d(ship_hold, containers, debug_plots=False, output_dir="RELATORIO_FINAL/03_Evolucao_MaxRects"):
    """
    Implementação do algoritmo MaxRects 3D com snapshots organizados.
    """
    free_spaces = [FreeSpace(ship_hold.width, ship_hold.height, ship_hold.length)]
    sorted_containers = sorted(containers, key=lambda c: c.volume, reverse=True)
    
    packed_count = 0
    total_to_pack = len(sorted_containers)
    milestones = {
        int(total_to_pack * 0.25): "1_25_porcento",
        int(total_to_pack * 0.50): "2_50_porcento",
        int(total_to_pack * 0.75): "3_75_porcento",
        int(total_to_pack * 1.00): "4_100_porcento"
    }

    for i, container in enumerate(sorted_containers):
        best_space = None
        best_fit_score = float('inf')

        for space in free_spaces:
            if space.fits(container):
                score = min(space.width - container.width, 
                            space.height - container.height, 
                            space.length - container.length)
                if score < best_fit_score:
                    best_fit_score = score
                    best_space = space
        
        if best_space:
            x, y, z = best_space.x, best_space.y, best_space.z
            ship_hold.add_container(container, x, y, z)
            packed_count += 1

            if debug_plots and packed_count in milestones:
                label = milestones[packed_count]
                plot_ship_hold(ship_hold, f"MR Evolução - {label}", f"{output_dir}/passo_{label}.png")
            
            new_free_spaces = []
            placed_box = FreeSpace(container.width, container.height, container.length, x, y, z)
            
            for space in free_spaces:
                if space.intersects(placed_box):
                    if placed_box.x > space.x:
                        new_free_spaces.append(FreeSpace(placed_box.x - space.x, space.height, space.length, space.x, space.y, space.z))
                    if placed_box.x + placed_box.width < space.x + space.width:
                        new_free_spaces.append(FreeSpace(space.x + space.width - (placed_box.x + placed_box.width), space.height, space.length, placed_box.x + placed_box.width, space.y, space.z))
                    if placed_box.y > space.y:
                        new_free_spaces.append(FreeSpace(space.width, placed_box.y - space.y, space.length, space.x, space.y, space.z))
                    if placed_box.y + placed_box.height < space.y + space.height:
                        new_free_spaces.append(FreeSpace(space.width, space.y + space.height - (placed_box.y + placed_box.height), space.length, space.x, placed_box.y + placed_box.height, space.z))
                    if placed_box.z > space.z:
                        new_free_spaces.append(FreeSpace(space.width, space.height, placed_box.z - space.z, space.x, space.y, space.z))
                    if placed_box.z + placed_box.length < space.z + space.length:
                        new_free_spaces.append(FreeSpace(space.width, space.height, space.z + space.length - (placed_box.z + placed_box.length), space.x, space.y, placed_box.z + placed_box.length))
                else:
                    new_free_spaces.append(space)
            
            cleaned_spaces = []
            for j, s1 in enumerate(new_free_spaces):
                is_contained = False
                for k, s2 in enumerate(new_free_spaces):
                    if j != k and s2.contains(s1):
                        is_contained = True
                        break
                if not is_contained:
                    cleaned_spaces.append(s1)
            free_spaces = cleaned_spaces

    return packed_count
