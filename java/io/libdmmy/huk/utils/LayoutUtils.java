package io.libdmmy.huk.utils;

import android.widget.RelativeLayout;

public class LayoutUtils {
	public static RelativeLayout.LayoutParams rlmpmp() {
		return new RelativeLayout.LayoutParams(RelativeLayout.LayoutParams.MATCH_PARENT, RelativeLayout.LayoutParams.MATCH_PARENT);
	}
	
	public static RelativeLayout.LayoutParams rlwcwc() {
		return new RelativeLayout.LayoutParams(RelativeLayout.LayoutParams.WRAP_CONTENT, RelativeLayout.LayoutParams.WRAP_CONTENT);
	}
	
	public static RelativeLayout.LayoutParams rlmpwc() {
		return new RelativeLayout.LayoutParams(RelativeLayout.LayoutParams.MATCH_PARENT, RelativeLayout.LayoutParams.WRAP_CONTENT);
	}
}
