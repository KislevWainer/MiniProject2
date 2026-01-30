import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def calc_mean_erp(trial_points, ecog_data):
    trial_points = pd.read_csv(trial_points).astype(int)
    ecog_data = pd.read_csv(ecog_data).values.squeeze()

    # define parameters 
    pre = 200
    post = 1000
    window_len = pre + 1 + post  # 1201

    fingers_erp_mean = np.zeros((5, window_len))

    # loop over fingers 
    for finger in range(1, 6):
        finger_trials = trial_points[trial_points.iloc[:, 2] == finger]

        segments = []

        for _, row in finger_trials.iterrows():
            start_idx = row.iloc[0]

            segment = ecog_data[start_idx - pre : start_idx + post + 1]

            # make sure length is correct 
            if len(segment) == window_len:
                segments.append(segment)

        segments = np.array(segments)

        # average across trials
        fingers_erp_mean[finger - 1, :] = segments.mean(axis=0)
        
        plt.plot(fingers_erp_mean[finger - 1], label=f'Finger {finger}')

    plt.xlabel('Time (ms)')
    plt.ylabel('ECoG signal')
    plt.title('Mean ERP per Finger')
    plt.legend()
    plt.show()

    return fingers_erp_mean
