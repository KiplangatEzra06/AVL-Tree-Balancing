# AVL Tree Balancing

This example demonstrates the construction and balancing of an AVL tree.

## Step 1: Build the AVL tree

Insert the following values:

```text
40, 30, 50, 20, 60, 35, 45, 46, 41, 70
```

All insertions preserve the AVL balance, so no rotations are required:

```text
            40
          /    \
        30      50
       /  \    /  \
     20   35  45   60
             /  \    \
           41   46    70
```

## Step 2: Insert 44

`44` is inserted to the right of `41`:

```text
            40
          /    \
        30      50
       /  \    /  \
     20   35  45   60
             /  \    \
           41   46    70
             \
             44
```

## Step 3: Restore balance

After insertion, the balance factors become:

```text
Node 40: left height 2, right height 4, balance factor -2
Node 50: left height 1, right height 3, balance factor -2
```

For node `40`, the right subtree is heavier and node `50` is also right-heavy. This is a **right-right (RR) imbalance**.

Perform:

1. A right rotation at `50`.
2. A left rotation at `40`.

## Final balanced tree

```text
              45
           /      \
         40        50
        /  \      /  \
      30    41   46   60
     /  \     \         \
   20   35    44         70
```

Every node now has a balance factor between `-1` and `1`.
