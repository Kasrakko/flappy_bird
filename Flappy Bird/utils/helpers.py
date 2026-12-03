import pygame

##################################################
# LOAD IMAGE HELPER FUNCTION
##################################################
def load_image(path, size=None):
    """
    Load an image from disk.

    Args:
        path (str): Image file path.
        size (tuple, optional): (width, height)

    Returns:
        pygame.Surface
    """

    # این برای فایل‌هایی که پس‌زمینه شفاف دارند (مثل پرنده، لوله و...) ضروری است.
    image = pygame.image.load(path).convert_alpha()

    if size is not None:
        image = pygame.transform.scale(image, size)

    return image