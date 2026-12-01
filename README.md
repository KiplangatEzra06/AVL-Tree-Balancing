Step 1: Build the AVL tree (40, 30, 50, 20, 60, 35, 45, 46, 41, 70)

All ten insertions keep the tree balanced, so no rotations are needed:

            40
          /    \
        30      50
       /  \    /  \
     20   35  45   60
             /  \    \
           41   46    70

Step 2: Insert 44

44 goes 40 → 50 → 45 → 41 → right child of 41. Going back up, node 40 becomes unbalanced: its left subtree has height 2 and its right subtree has height 4, so the balance factor is -2. The right child (50) is left-heavy, so this is a Right-Left (RL) case:

Right-rotate at 50, which makes 45 the root of that subtree.
Left-rotate at 40, which makes 45 the new root.

              45
           /      \
         40        50
        /  \      /  \
      30    41   46   60
     /  \     \         \
   20   35    44         70
