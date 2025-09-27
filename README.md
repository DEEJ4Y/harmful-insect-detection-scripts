## What it Does (Flow)

1. **Initialization**

   - Loads a quantized **MobileNetV2** model.
   - Defines helper lists and functions.
   - Deletes all files in the `images` folder (ensuring it starts empty).

2. **Main Loop**

   - Enters an infinite loop.
   - Lists files in the `images` folder.
   - Calls `process_image(image_path)` for each file found.

3. **`process_image` Function**

   - Loads and preprocesses the image:

     - Resize
     - Center-crop
     - Normalize

   - Runs the model and retrieves **top-k indices** (currently `k=50`).
   - Computes **softmax probabilities** for those indices.
   - Iterates through candidate classes:

     - If `prob > 0.1` **and** the class matches an entry in the _harmful_ list (`is_harmful`):

       - Renames/moves the image into the `harmful` folder with a class prefix.
       - Breaks out of the loop.

     - Otherwise: deletes the image.

   - Updates the attached LCD with:

     - Timestamp
     - Result (harmful or non-harmful)

## Tracking of Completed Images

- **No explicit tracking:**

  - No database, CSV, or log file.

- **Implicit tracking by file handling:**

  - Harmful images → moved into the `harmful` folder (persistent and inspectable).
  - Non-harmful images → deleted (no record).

- **On restart:**

  - All files in `images` are deleted.
  - Any previously unprocessed files are wiped.
  - No durable history exists across runs.
